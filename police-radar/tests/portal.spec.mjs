import { test, expect } from '@playwright/test';
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../index.html', import.meta.url), 'utf8');
test.beforeEach(async ({ page }) => {
  await page.route('https://safety.test/**', route => route.fulfill({ contentType: 'text/html; charset=utf-8', body: html }));
  await page.goto('https://safety.test/');
});
test('mobile navigation and emergency links', async ({page}) => {
  await page.setViewportSize({width:390,height:844});
  const nav=page.locator('#safety-mobile-nav');
  await expect(nav).toBeVisible();
  await nav.locator('a[href="#quick-help"]').click();
  await expect(page).toHaveURL(/#quick-help$/);
  await expect(page.locator('#quick-help a[href="tel:110"]')).toBeVisible();
  await expect(page.locator('#quick-help a[href="tel:112"]')).toBeVisible();
});
test('privacy cleaner rejects signed links and clears stale results', async ({page}) => {
  await page.locator('#pc-input').fill('https://example.com/?utm_source=test&id=123');
  await page.locator('#pc-run').click();
  await expect(page.locator('#pc-output')).toHaveValue('https://example.com/?id=123');
  await page.locator('#pc-input').fill('https://example.com/?token=test&utm_source=x');
  await expect(page.locator('#pc-copy')).toBeDisabled();
  await page.locator('#pc-run').click();
  await expect(page.locator('#pc-output')).toHaveValue('');
});
test('password visibility and reset', async ({page}) => {
  await page.locator('#cy-generate').click();
  await expect(page.locator('#cy-password')).toHaveValue(/^.{24}$/);
  await expect(page.locator('#cy-password')).toHaveAttribute('type','password');
  await page.locator('#cy-reveal').click();
  await expect(page.locator('#cy-password')).toHaveAttribute('type','text');
  await page.locator('#cy-erase').click();
  await expect(page.locator('#cy-password')).toHaveValue('');
  await expect(page.locator('#cy-copy')).toBeDisabled();
});
test('academy progress and feedback', async ({page}) => {
  await expect(page.locator('#ca-position')).toHaveText('Übung 1 von 10');
  await page.locator('#ca-options button').nth(1).click();
  await expect(page.locator('#ca-feedback')).toContainText('Richtig.');
  await expect(page.locator('#ca-progress')).toHaveJSProperty('value',1);
  await page.locator('#ca-next').click();
  await expect(page.locator('#ca-position')).toHaveText('Übung 2 von 10');
});
test('local SHA-256 calculation and comparison', async ({page}) => {
  await page.locator('#fp-file').setInputFiles({name:'abc.txt',mimeType:'text/plain',buffer:Buffer.from('abc')});
  await page.locator('#fp-calc').click();
  const hash='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad';
  await expect(page.locator('#fp-output')).toHaveValue(hash);
  await page.locator('#fp-expected').fill(hash);
  await page.locator('#fp-compare').click();
  await expect(page.locator('#fp-status')).toContainText('Prüfsummen stimmen überein');
});
