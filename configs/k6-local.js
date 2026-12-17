// Adapt only for an explicitly authorized isolated synthetic service.
// Loopback fixture only, low fixed request count, no redirects or real credentials.
import http from 'k6/http';
import { check } from 'k6';
export const options = {
  vus: 1, iterations: 3, maxDuration: '10s',
  maxRedirects: 0,
  thresholds: { checks: ['rate==1'] },
};
export default function () {
  if (__ENV.GOHARD_LOCAL_TEST_APPROVED !== 'YES') {
    throw new Error('Local test approval required');
  }
  const r = http.get('http://127.0.0.1:8080/health', { timeout: '2s', redirects: 0 });
  check(r, { 'fixture healthy': x => x.status === 200 });
}
