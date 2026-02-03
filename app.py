# -*- coding: utf-8 -*-
"""FLUX.1-schnell 文生图 WebUI 演示（不加载真实模型权重）。"""
from __future__ import annotations

import gradio as gr


def fake_load_model():
    """模拟加载模型，实际不下载权重，仅用于界面演示。"""
    return "模型状态：FLUX.1-schnell 已就绪（演示模式，未加载真实权重）"


def fake_generate(prompt: str, num_steps: int, guidance_scale: float) -> tuple[str, str | None]:
    """模拟根据文本提示生成图像，返回说明文字与占位图路径（可选）。"""
    if not (prompt or "").strip():
        return "请输入文本描述以生成图像。", None
    msg = (
        "[演示] 已根据您的提示进行模拟推理（未加载真实模型）。\n\n"
        f"提示词：{prompt}\n"
        f"采样步数：{num_steps}\n"
        f"引导强度：{guidance_scale}\n\n"
        "加载真实 FLUX.1-schnell 后，将在此处显示生成的图像。"
    )
    return msg, None


def build_ui():
    with gr.Blocks(title="FLUX.1-schnell 文生图 WebUI") as demo:
        gr.Markdown("## FLUX.1-schnell 文生图 · WebUI 演示")
        gr.Markdown(
            "本界面以交互方式展示 FLUX.1-schnell  rectified flow 文生图模型的典型使用流程，"
            "包括模型加载状态与根据文本提示生成图像的展示。"
        )

        with gr.Row():
            load_btn = gr.Button("加载模型（演示）", variant="primary")
            status_box = gr.Textbox(label="模型状态", value="尚未加载", interactive=False)
        load_btn.click(fn=fake_load_model, outputs=status_box)

        with gr.Tabs():
            with gr.Tab("文生图"):
                gr.Markdown("在下方输入文本描述，设置采样步数与引导强度，即可模拟生成图像。")
                with gr.Row():
                    with gr.Column():
                        prompt_in = gr.Textbox(
                            label="文本提示",
                            placeholder="例如：a cat sitting on a sofa, oil painting style",
                            lines=3,
                        )
                        num_steps = gr.Slider(
                            minimum=1, maximum=4, value=2, step=1, label="采样步数 (1–4)"
                        )
                        guidance_scale = gr.Slider(
                            minimum=1.0, maximum=5.0, value=3.5, step=0.1, label="引导强度"
                        )
                        run_btn = gr.Button("生成图像（演示）")
                    with gr.Column():
                        out_text = gr.Textbox(
                            label="运行说明", lines=8, interactive=False
                        )
                        out_image = gr.Image(label="生成图像（占位）", type="filepath")
                run_btn.click(
                    fn=fake_generate,
                    inputs=[prompt_in, num_steps, guidance_scale],
                    outputs=[out_text, out_image],
                )

        gr.Markdown(
            "---\n*说明：当前为轻量级演示界面，未实际下载与加载 FLUX.1-schnell 模型参数。*"
        )

    return demo


def main():
    app = build_ui()
    app.launch(server_name="127.0.0.1", server_port=58760, share=False)


if __name__ == "__main__":
    main()
