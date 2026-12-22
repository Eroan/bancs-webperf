import { renderToString } from '@vue/server-renderer';
import { creer } from './vue-app.js';
export const rendu = (cas, n) => renderToString(creer(cas, n));
