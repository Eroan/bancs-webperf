import http from 'k6/http';
const cible = __ENV.CIBLE;                        // cache, parametre ou recherche
const url = () => cible === 'recherche' ? `http://banccharge-front/?s=mot${Math.floor(Math.random() * 1e9)}`
  : cible === 'parametre' ? `http://banccharge-front/?v=${Math.floor(Math.random() * 1e9)}` : 'http://banccharge-front/';
export const options = {
  scenarios: { p: { executor: 'constant-arrival-rate', rate: Number(__ENV.DEBIT), timeUnit: '1s', duration: '6s', preAllocatedVUs: 100, maxVUs: 400 } },
  summaryTrendStats: ['med', 'p(95)', 'max'],
  thresholds: { http_req_failed: ['rate<0.01'], http_req_duration: ['p(95)<2000'], dropped_iterations: ['count<1'] },
};
export default () => { http.get(url(), { tags: { name: cible }, timeout: '20s' }); };
