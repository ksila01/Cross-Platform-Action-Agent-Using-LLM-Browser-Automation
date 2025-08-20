from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .parser import parse_email_task
from .planner import plan_steps
from .runtime import GenericUIAgent
from .logger import RunLogger
from .adapters.gmail import GmailAdapter
from .adapters.outlook import OutlookAdapter

app = FastAPI(title="Cross-Platform Action Agent")

class SendEmailIn(BaseModel):
    command: str = Field(..., description="Natural language instruction")
    provider: str = Field("gmail", pattern="^(gmail|outlook)$")
    auth: str | None = None
    headed: bool = False

@app.post('/send-email')
def send_email(body: SendEmailIn):
    task = parse_email_task(body.command)
    adapter = GmailAdapter() if body.provider == 'gmail' else OutlookAdapter()
    plan = plan_steps(task, adapter.name)

    logger = RunLogger(provider=adapter.name)
    try:
        agent = GenericUIAgent(adapter=adapter, logger=logger, headless=not body.headed, auth_state=body.auth)
        agent.run(task, plan)
        return {"status":"ok","run_dir":logger.run_dir,"provider":adapter.name,"task":task.__dict__}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
