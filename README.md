# ComfyUI-NAI-Converter (NTL Converter)

This project provides a custom node for ComfyUI that converts NovelAI (NAI) style prompts to the standard ComfyUI (Local) prompt format.

**Features:**
*   **Parenthesis Escaping:** Automatically escapes unescaped parentheses `(` and `)` that are not part of a valid weight syntax, preventing them from being misinterpreted by ComfyUI.
*   **Weight Syntax Conversion:** Converts specific NAI weight syntax (e.g., `weight::tag::`) into the standard ComfyUI format `(tag:weight)`.
*   **Weight Capping:** Automatically limits the converted weight to a maximum of `1.5` to prevent over-weighting issues in local models.

이 프로젝트는 NovelAI(NAI) 스타일의 프롬프트를 일반적인 ComfyUI(로컬) 프롬프트 형식으로 변환해주는 ComfyUI 커스텀 노드입니다.

**주요 기능:**
*   **괄호 이스케이프 처리:** 가중치 문법에 속하지 않은 일반 괄호 `(` 및 `)`를 자동으로 이스케이프 처리하여 ComfyUI가 잘못 해석하는 것을 방지합니다.
*   **가중치 문법 변환:** NAI 특유의 가중치 문법(예: `weight::tag::`)을 ComfyUI 표준 형식인 `(tag:weight)`으로 변환합니다.
*   **가중치 제한:** 로컬 모델에서 가중치가 과도하게 적용되는 것을 방지하기 위해 변환된 가중치의 최댓값을 `1.5`로 자동 제한합니다.
