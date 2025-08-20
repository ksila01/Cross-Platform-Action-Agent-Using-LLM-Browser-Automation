from .models import ActionPlan, Step, EmailTask

def plan_steps(task: EmailTask, provider: str) -> ActionPlan:
    steps = [
        Step(name="open_compose"),
        Step(name="fill_to", params={"recipients": task.to}),
    ]
    if task.cc:
        steps.append(Step(name="fill_cc", params={"recipients": task.cc}))
    if task.bcc:
        steps.append(Step(name="fill_bcc", params={"recipients": task.bcc}))

    steps.extend([
        Step(name="fill_subject", params={"subject": task.subject or ""}),
        Step(name="fill_body", params={"body": task.body or ""}),
    ])

    if task.attachments:
        steps.append(Step(name="attach_files", params={"paths": task.attachments}))

    steps.append(Step(name="send"))
    return ActionPlan(steps=steps)
