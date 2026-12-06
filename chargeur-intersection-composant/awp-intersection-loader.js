/**
 * AwpIntersectionLoader — charge le script d'un composant quand ce composant approche du viewport.
 *
 * Balisage : un script inerte (type inconnu du navigateur : ni téléchargé, ni exécuté) qui désigne
 * sa cible par un sélecteur CSS.
 *   <script type="delay/intersectionload" data-target="#carte" src="/js/carte.js"></script>
 *   <script type="delay/intersectionload" data-target="#carte">initCarte();</script>
 * Composant absent de la page : le script n'est jamais chargé.
 *
 * Après chargement d'un script externe, l'événement `<sélecteur>-loaded` (ex. « #carte-loaded ») est
 * émis sur document, avec detail.src. Un script inline s'exécute dès son insertion, sans attendre
 * les scripts externes de la même cible : s'il en dépend, il écoute cet événement.
 * Charger ce fichier en defer.
 */
class AwpIntersectionLoader {
    constructor({ rootMargin = '200px 0px' } = {}) {
        this.rootMargin = rootMargin; // anticipe : le script part avant que le composant soit visible
        this.targetsToScripts = new Map();
        document.querySelectorAll('script[type="delay/intersectionload"][data-target]').forEach(script => {
            const target = document.querySelector(script.dataset.target);
            if (!target) return;
            if (!this.targetsToScripts.has(target)) this.targetsToScripts.set(target, []);
            this.targetsToScripts.get(target).push(script);
        });
        this._observe();
    }

    _observe() {
        if (!('IntersectionObserver' in window)) {
            // Sans IntersectionObserver : tout charger plutôt que rien
            this.targetsToScripts.forEach(scripts => this._loadAll(scripts));
            return;
        }
        const observer = new IntersectionObserver((entries, obs) => {
            entries.forEach(entry => {
                if (!entry.isIntersecting) return;
                obs.unobserve(entry.target);
                this._loadAll(this.targetsToScripts.get(entry.target) || []);
            });
        }, {
            rootMargin: this.rootMargin,
            threshold: 0 // un seuil en ratio n'est jamais atteint par une cible plus haute que viewport / seuil
        });
        this.targetsToScripts.forEach((scripts, target) => observer.observe(target));
    }

    _loadAll(scripts) {
        const run = () => scripts.forEach(script => this._loadScript(script));
        if ('requestIdleCallback' in window) {
            window.requestIdleCallback(run, { timeout: 2000 }); // plafond si le thread principal reste occupé
        } else {
            setTimeout(run, 0); // Safari : pas de requestIdleCallback
        }
    }

    _loadScript(script) {
        const newScript = document.createElement('script');
        Array.from(script.attributes).forEach(attr => {
            if (attr.name !== 'type') newScript.setAttribute(attr.name, attr.value);
        });
        // L'attribut nonce est masqué (vidé) après l'analyse : seule la propriété garde la valeur,
        // sans quoi une CSP à nonce bloque le script recréé.
        if (script.nonce) newScript.nonce = script.nonce;

        if (script.src) {
            newScript.async = false; // scripts externes exécutés dans l'ordre du document, pas d'arrivée
            newScript.addEventListener('load', () => {
                document.dispatchEvent(new CustomEvent(`${script.dataset.target}-loaded`, { detail: { src: script.src } }));
            });
        } else {
            newScript.textContent = script.textContent;
        }
        script.replaceWith(newScript);
    }

    static run(options) {
        return new AwpIntersectionLoader(options);
    }
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => AwpIntersectionLoader.run());
} else {
    AwpIntersectionLoader.run(); // fichier chargé après DOMContentLoaded (async, injection tardive)
}
