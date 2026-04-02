from maa.agent.agent_server import AgentServer
from maa.custom_action import CustomAction
from maa.context import Context


@AgentServer.custom_action("report_screen_text")
class ReportScreenTextAction(CustomAction):
    def run(
        self,
        context: Context,
        argv: CustomAction.RunArg,
    ) -> bool:
        text = argv.detail.strip() if argv.detail else "未识别到文字"
        print(f"OCR识别结果:\n{text}")
        return True
