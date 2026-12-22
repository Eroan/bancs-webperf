import { renderToString } from 'react-dom/server';
import { App } from './react-app.jsx';
export const rendu = (cas, n) => renderToString(<App cas={cas} n={n} />);
