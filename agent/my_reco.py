from maa.agent.agent_server import AgentServer
from maa.custom_recognition import CustomRecognition
from maa.context import Context


def _extract_box(reco_detail) -> tuple[int, int, int, int]:
    if not reco_detail:
        return (0, 0, 0, 0)

    best_result = getattr(reco_detail, "best_result", None)
    box = getattr(best_result, "box", None)
    if not box:
        return (0, 0, 0, 0)

    return tuple(box)


def _extract_texts(reco_detail) -> list[str]:
    if not reco_detail:
        return []

    texts: list[str] = []

    for attr in ("filtered_results", "all_results"):
        results = getattr(reco_detail, attr, None) or []
        for result in results:
            text = getattr(result, "text", None)
            if text:
                texts.append(str(text).strip())

    if not texts:
        best_result = getattr(reco_detail, "best_result", None)
        text = getattr(best_result, "text", None)
        if text:
            texts.append(str(text).strip())

    deduped: list[str] = []
    for text in texts:
        if text and text not in deduped:
            deduped.append(text)

    return deduped


@AgentServer.custom_recognition("read_screen_text")
class ReadScreenTextRecognition(CustomRecognition):
    def analyze(
        self,
        context: Context,
        argv: CustomRecognition.AnalyzeArg,
    ) -> CustomRecognition.AnalyzeResult:
        reco_detail = context.run_recognition("ReadScreenTextOCR", argv.image)
        texts = _extract_texts(reco_detail)
        detail = "\n".join(texts) if texts else "未识别到文字"

        return CustomRecognition.AnalyzeResult(
            box=_extract_box(reco_detail),
            detail=detail,
        )
