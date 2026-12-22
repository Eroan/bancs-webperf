import http from 'k6/http';
export const options = { scenarios: { ouvert: { executor: 'constant-arrival-rate', rate: 50, timeUnit: '1s', duration: '20s', preAllocatedVUs: 50, maxVUs: 400 } }, summaryTrendStats: ['med', 'p(90)', 'p(95)', 'p(99)', 'max'] };
export default () => { http.get('http://banccharge-srv:3000/'); };
