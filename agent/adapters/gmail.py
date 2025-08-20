from .base import EmailProviderAdapter
from playwright.sync_api import Page

class GmailAdapter(EmailProviderAdapter):
    name = 'gmail'

    def navigate(self, page: Page) -> None:
        page.goto('https://mail.google.com/mail/u/0/#inbox', wait_until='load')

    def ensure_ready(self, page: Page) -> None:
        page.get_by_role('button', name='Compose').wait_for()

    def open_compose(self, page: Page) -> None:
        page.get_by_role('button', name='Compose').click()

    def fill_to(self, page: Page, recipients):
        to = page.locator("textarea[name=to], input[aria-label='To']").first
        to.click()
        to.fill(','.join(recipients))

    def fill_subject(self, page: Page, subject: str):
        page.locator("input[name=subjectbox]").fill(subject or '')

    def fill_body(self, page: Page, body: str):
        page.locator("div[aria-label='Message Body'], div[role='textbox']").first.click()
        page.keyboard.type(body or '')

    def send(self, page: Page) -> None:
        page.get_by_role('button', name='Send').click()
        # Wait for 'Message sent' snackbar
        page.locator("text=Message sent").first.wait_for(timeout=5000)
