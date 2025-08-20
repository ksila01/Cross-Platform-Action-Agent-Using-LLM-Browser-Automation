from .base import EmailProviderAdapter
from playwright.sync_api import Page

class OutlookAdapter(EmailProviderAdapter):
    name = 'outlook'

    def navigate(self, page: Page) -> None:
        page.goto('https://outlook.office.com/mail/', wait_until='load')

    def ensure_ready(self, page: Page) -> None:
        page.get_by_role('button', name='New mail').wait_for()

    def open_compose(self, page: Page) -> None:
        # Some tenants show 'New message'
        btn = page.get_by_role('button', name='New mail')
        if not btn.is_visible():
            btn = page.get_by_role('button', name='New message')
        btn.click()

    def fill_to(self, page: Page, recipients):
        # Outlook often has a combobox for 'To'
        to = page.get_by_label('To')
        if not to or not to.is_visible():
            to = page.locator("input[aria-label='To'], div[role='textbox'][contenteditable='true']").first
        to.click()
        page.keyboard.type(','.join(recipients))

    def fill_subject(self, page: Page, subject: str):
        page.locator("input[aria-label='Add a subject']").fill(subject or '')

    def fill_body(self, page: Page, body: str):
        page.locator("div[aria-label='Message body'], div[role='textbox']").first.click()
        page.keyboard.type(body or '')

    def send(self, page: Page) -> None:
        # Some tenants use title tooltip
        btn = page.get_by_role('button', name='Send')
        if not btn.is_visible():
            btn = page.locator("button[title='Send']").first
        btn.click()
        # Wait for 'Sent' toast if available
        page.wait_for_timeout(800)
