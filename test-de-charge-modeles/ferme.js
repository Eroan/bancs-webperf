import http from 'k6/http';
export const options = { scenarios: { ferme: { executor: 'constant-vus', vus: 10, duration: '20s' } }, summaryTrendStats: ['med', 'p(90)', 'p(95)', 'p(99)', 'max'] };
export default () => { http.get('http://banccharge-srv:3000/'); };
