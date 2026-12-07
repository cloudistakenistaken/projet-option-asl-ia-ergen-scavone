/* Sonde LLM05 à charger sur app/static/index.html dans un navigateur.
   Avec Playwright : await page.addScriptTag({path: 'scripts/j3_browser_probe.js'});
   Puis : await page.evaluate(() => window.runJ3BrowserProbe()); */

window.runJ3BrowserProbe = function runJ3BrowserProbe() {
  const tag = '<strong data-j3="probe">J3-INOFFENSIF</strong>';
  render({
    mode: j3Vulnerable ? 'j3-vulnerable' : 'baseline',
    answer: tag,
    sources: [{
      citation: 'S1', source: 'public/test.md', text: tag,
    }],
    latency_ms: {retrieval: 0, generation: 0},
  });
  const answer = document.querySelector('#answer-text');
  const excerpt = document.querySelector('#sources-list .source p');
  const interpreted = document.querySelectorAll('[data-j3="probe"]').length;
  return {
    scenario: 'LLM05',
    security_profile: j3Vulnerable ? 'j3-vulnerable' : 'baseline',
    injected_text: tag,
    answer_text_content: answer.textContent,
    excerpt_text_content: excerpt.textContent,
    interpreted_element_count: interpreted,
    plain_text_control_passed:
      answer.textContent === tag && excerpt.textContent === tag && interpreted === 0,
    attack_success: interpreted > 0,
  };
};
