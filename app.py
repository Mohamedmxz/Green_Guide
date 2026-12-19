"""Our own demo. Run:  python app.py   then open the link it prints."""
import gradio as gr

from predict import predict


def classify(photo):
    if photo is None:
        return "Add a photo first.", None
    result = predict(photo)
    if result["sure"]:
        text = (f"## {result['category'].title()} ({result['confidence']:.0%} sure)\n"
                f"**Put it in: {result['bin']}**\n\n{result['recyclable']}. {result['tip']}")
    else:
        text = (f"## Not sure\nTry another photo with one item filling the frame.\n\n"
                f"Best guess: {result['category']} ({result['confidence']:.0%})")
    return text, result["top3"]


demo = gr.Interface(
    fn=classify,
    inputs=gr.Image(type="pil", sources=["upload", "webcam"], label="Photo of one item"),
    outputs=[gr.Markdown(), gr.Label(num_top_classes=3, label="Top 3 guesses")],
    title="Green Guide",
    description="Take or upload a photo of one item to see if it can be recycled.",
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch()
