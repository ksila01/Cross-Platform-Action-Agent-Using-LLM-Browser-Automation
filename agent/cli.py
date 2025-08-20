import argparse
from .parser import parse_email_task
from .planner import plan_steps
from .runtime import GenericUIAgent
from .logger import RunLogger
from .adapters.gmail import GmailAdapter
from .adapters.outlook import OutlookAdapter

def main():
    ap = argparse.ArgumentParser(description='Cross-Platform Email Agent')
    ap.add_argument('command', type=str, help='Natural language command')
    ap.add_argument('--provider', choices=['gmail','outlook'], required=True)
    ap.add_argument('--auth', type=str, help='Path to Playwright storage_state JSON (auth_*.json)')
    ap.add_argument('--headed', action='store_true', help='Run with a visible browser')
    args = ap.parse_args()

    task = parse_email_task(args.command)
    adapter = GmailAdapter() if args.provider == 'gmail' else OutlookAdapter()
    plan = plan_steps(task, adapter.name)

    logger = RunLogger(provider=adapter.name)
    agent = GenericUIAgent(adapter=adapter, logger=logger, headless=not args.headed, auth_state=args.auth)
    agent.run(task, plan)
    print(f"Run artifacts saved in: {logger.run_dir}")

if __name__ == '__main__':
    main()
