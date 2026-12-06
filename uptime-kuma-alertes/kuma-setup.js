// Crée l'administrateur du banc, une notification webhook et les quatre sondes (API socket.io d'Uptime Kuma).
// Arguments : URL de Kuma, URL de la cible vue du conteneur, jeton de la sonde Push. Mot de passe lu dans KUMA_PW_FILE.
const { io } = require("socket.io-client");
const fs = require("fs");
const [url, cible, token] = process.argv.slice(2);
const pw = fs.readFileSync(process.env.KUMA_PW_FILE, "utf8").trim();
const s = io(url, { transports: ["websocket"] });
const emit = (ev, ...a) => new Promise((r) => s.emit(ev, ...a, r));
const base = { method: "GET", interval: 20, retryInterval: 20, maxretries: 1, resendInterval: 0, accepted_statuscodes: ["200-299"],
  maxredirects: 10, timeout: 16, ignoreTls: false, upsideDown: false, expiryNotification: false, domainExpiryNotification: false,
  kafkaProducerBrokers: [], kafkaProducerSaslOptions: {}, conditions: [], rabbitmqNodes: [], active: true };
const sortie = { sondes: {} };
// Le serveur n'enregistre ses gestionnaires qu'après quelques étapes asynchrones (envoi de « info », puis « setup » et
// « loginRequired ») : un appel émis dès « connect » est perdu. On attend « loginRequired », plus une demi-seconde.
s.once("loginRequired", () => setTimeout(cree, 500));
async function cree() {
  const arret = (etape, r) => { console.log(JSON.stringify({ ...sortie, erreur: etape, msg: r && r.msg })); process.exit(1); };
  setTimeout(() => arret("délai dépassé"), 60000);
  const st = await emit("setup", "banc", pw); sortie.setup = st.ok; if (!st.ok) arret("setup", st);
  const lg = await emit("login", { username: "banc", password: pw, token: "" }); sortie.login = lg.ok; if (!lg.ok) arret("login", lg);
  const n = await emit("addNotification", { name: "webhook banc", type: "webhook", webhookURL: cible + "/webhook", webhookContentType: "json", isDefault: false, applyExisting: false }, null);
  sortie.notification = n.ok;
  const nl = { [n.id]: true };
  const m = [
    { ...base, type: "keyword", name: "M1 mot-cle fin de document", url: cible + "/page?m=1", keyword: "</html>", notificationIDList: nl },
    { ...base, type: "http", name: "M2 code HTTP seul", url: cible + "/page?m=2", notificationIDList: nl },
    { ...base, type: "keyword", name: "M3 mot-cle en tete", url: cible + "/page?m=3", keyword: "Banc supervision", notificationIDList: nl },
    { ...base, type: "push", name: "M4 push", pushToken: token, interval: 30, maxretries: 0, notificationIDList: nl },
  ];
  for (const x of m) { const r = await emit("add", x); sortie.sondes[x.name] = r.ok ? "ok" : (r.msg || "refus"); }
  console.log(JSON.stringify(sortie));
  s.close(); process.exit(0);
}
let essais = 0;   // le serveur peut refuser le WebSocket quelques secondes après avoir répondu en HTTP
s.on("connect_error", (e) => { if (++essais >= 30) { console.log(JSON.stringify({ erreur: e.message })); process.exit(1); } });
