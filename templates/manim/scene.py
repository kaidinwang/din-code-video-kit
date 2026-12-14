# Din Manim 科普模板：純程式碼算動畫
# 執行：manim render -qm scene.py DinExplainer
from manim import *

class DinExplainer(Scene):
    def construct(self):
        # 開頭先講結論
        title = Text("先講結論", font_size=36, color=GREEN)
        main = Text("頭皮出油，不是洗不夠", font_size=48)
        title.next_to(main, UP)
        self.play(FadeIn(title), Write(main))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(main))

        # 一個畫面只講一件事
        points = ["油脂是保護層", "洗太兇更出油", "溫和淨化就好"]
        for i, text in enumerate(points, 1):
            tag = Text(f"重點 {i}", font_size=32, color=GREEN)
            body = Text(text, font_size=52)
            tag.next_to(body, UP)
            self.play(FadeIn(tag), Write(body))
            self.wait(1.2)
            self.play(FadeOut(tag), FadeOut(body))

        # 結尾給下一步
        end = Text("先存起來，下次洗頭前看一次", font_size=44)
        self.play(Write(end))
        self.wait(2)
