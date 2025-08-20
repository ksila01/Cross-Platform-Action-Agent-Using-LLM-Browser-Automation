import os, time
from typing import Optional
from playwright.sync_api import sync_playwright, expect, TimeoutError as PWTimeoutError
from .logger import RunLogger

class GenericUIAgent:
    def __init__(self, adapter, logger: RunLogger, headless: bool = True, auth_state: Optional[str]=None):
        self.adapter = adapter
        self.logger = logger
        self.headless = headless
        self.auth_state = auth_state

    def run(self, task, plan):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=self.headless)
            context_kwargs = {}
            if self.auth_state and os.path.exists(self.auth_state):
                context_kwargs["storage_state"] = self.auth_state
            context = browser.new_context(**context_kwargs)
            page = context.new_page()
            self.adapter.navigate(page)
            self.adapter.ensure_ready(page)

            for step in plan.steps:
                self.logger.start(step)
                try:
                    fn = getattr(self.adapter, step.name)
                    fn(page, **(step.params or {}))
                    self.logger.ok(step)
                except Exception as e:
                    self.logger.fail(step, e)
                    try:
                        # Recovery: screenshot + retry once
                        self.logger.save_screenshot(page, f"error_{step.name}")
                        time.sleep(0.5)
                        fn = getattr(self.adapter, step.name)
                        fn(page, **(step.params or {}))
                        self.logger.ok(step)
                    except Exception as e2:
                        self.logger.fail(step, e2)
                        raise
            context.close()
            browser.close()
