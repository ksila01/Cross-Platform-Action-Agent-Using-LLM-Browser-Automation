from abc import ABC, abstractmethod
from typing import List
from playwright.sync_api import Page

class EmailProviderAdapter(ABC):
    name: str

    @abstractmethod
    def navigate(self, page: Page) -> None: ...
    @abstractmethod
    def ensure_ready(self, page: Page) -> None: ...
    @abstractmethod
    def open_compose(self, page: Page) -> None: ...
    @abstractmethod
    def fill_to(self, page: Page, recipients: List[str]) -> None: ...
    def fill_cc(self, page: Page, recipients: List[str]) -> None:
        pass
    def fill_bcc(self, page: Page, recipients: List[str]) -> None:
        pass
    @abstractmethod
    def fill_subject(self, page: Page, subject: str) -> None: ...
    @abstractmethod
    def fill_body(self, page: Page, body: str) -> None: ...
    def attach_files(self, page: Page, paths: List[str]) -> None:
        # Optional: implement in provider if desired
        pass
    @abstractmethod
    def send(self, page: Page) -> None: ...
