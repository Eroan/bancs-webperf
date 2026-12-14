// D'après TejasQ/react-transitions-inp, src/App.jsx au commit 69f736f (licence MIT, © 2026 Tejas Kumar).
// Ajouts de l'agence : mode « temoin » (gestionnaire de 100 ms, liste intacte), compteurs de lignes
// rendues (appels de Row) et de lignes commitées (effet de mise en page de List, qui ne court que
// pour un rendu commité), marque « prêt » au premier commit. Sonde : page.html (window.__perf).
import { Profiler, memo, startTransition, useDeferredValue, useLayoutEffect, useState } from "react";

const perf = window.__perf;
const params = new URLSearchParams(location.search);
const MODE = params.get("mode") ?? "urgent"; // urgent | transition | deferred | temoin
const ITEMS = Number(params.get("items") ?? 3000);
const WORK = Number(params.get("work") ?? 0.1); // ms d'attente active par ligne (horloge murale, non bridée)
const CELLS = Number(params.get("cells") ?? 0); // éléments ajoutés par ligne
const CAP = Number(params.get("cap") ?? Infinity); // lignes montées au plus

const words = ["paint", "layout", "fiber", "commit", "render", "frame", "input", "yield"];
const data = Array.from({ length: ITEMS }, (_, i) => `${words[i % 8]} ${words[(i * 7) % 8]} ${i}`);

function burn(ms) {
  const end = performance.now() + ms;
  while (performance.now() < end) {}
}

function Row({ text }) {
  perf.rowsRendered++;
  burn(WORK);
  if (!CELLS) return <li>{text}</li>;
  return (
    <li>
      {text}
      {Array.from({ length: CELLS }, (_, i) => (
        <span key={i}> {i}</span>
      ))}
    </li>
  );
}

const List = memo(function List({ query }) {
  const rows = data.filter((d) => d.includes(query.trim())).slice(0, CAP);
  useLayoutEffect(() => {
    perf.rowsCommitted += rows.length;
    perf.listCommits++;
  });
  return (
    <ul>
      {rows.map((text) => (
        <Row key={text} text={text} />
      ))}
    </ul>
  );
});

function onRender(id, phase, actualDuration, baseDuration, startTime, commitTime) {
  perf.commits.push({ id, phase, actualDuration, startTime, commitTime });
}

export function App() {
  const [input, setInput] = useState("");
  const [query, setQuery] = useState("");
  const deferred = MODE === "deferred" ? useDeferredValue(query) : query;
  useLayoutEffect(() => {
    perf.ready = performance.now();
  }, []);

  function onChange(e) {
    const value = e.target.value;
    if (MODE === "urgent") {
      setInput(value);
      setQuery(value);
    } else if (MODE === "transition") {
      setInput(value);
      startTransition(() => setQuery(value));
    } else if (MODE === "temoin") {
      setInput(value);
      burn(100); // témoin de durée connue : la liste ne change pas
    } else {
      setInput(value);
      setQuery(value);
    }
  }

  const listQuery = MODE === "deferred" ? deferred : query;
  return (
    <>
      <p>
        mode : <b id="mode">{MODE}</b>, {ITEMS} lignes, {WORK} ms par ligne
      </p>
      <input id="q" value={input} onChange={onChange} placeholder="Filtrer" autoFocus />
      <div>
        <Profiler id="list" onRender={onRender}>
          <List query={listQuery} />
        </Profiler>
      </div>
    </>
  );
}
