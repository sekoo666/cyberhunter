# interactive_visualizer.py
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

try:
    from PyQt5.QtWebEngineWidgets import QWebEngineView
except Exception:
    QWebEngineView = None


class InteractiveVisualizer(QWidget):
    """
    واجهة تفاعلية بسيطة باستخدام D3.js داخل QWebEngineView.
    """
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        if QWebEngineView:
            self.web_view = QWebEngineView()
            html_content = """
            <!DOCTYPE html>
            <html>
            <head>
              <meta charset="utf-8">
              <script src="https://d3js.org/d3.v6.min.js"></script>
              <style>
                body { font: 10px sans-serif; }
                .bar { fill: steelblue; }
              </style>
            </head>
            <body>
              <svg width="500" height="200"></svg>
              <script>
                var data = [4, 8, 15, 16, 23, 42];
                var svg = d3.select("svg"),
                    width = +svg.attr("width"),
                    height = +svg.attr("height");
                var x = d3.scaleBand().domain(d3.range(data.length)).range([0, width]).padding(0.1);
                var y = d3.scaleLinear().domain([0, d3.max(data)]).nice().range([height, 0]);
                svg.selectAll(".bar")
                  .data(data)
                  .enter().append("rect")
                  .attr("class", "bar")
                  .attr("x", function(d, i) { return x(i); })
                  .attr("y", function(d) { return y(d); })
                  .attr("height", function(d) { return height - y(d); })
                  .attr("width", x.bandwidth());
              </script>
            </body>
            </html>
            """
            self.web_view.setHtml(html_content)
            layout.addWidget(self.web_view)
        else:
            layout.addWidget(QLabel("واجهة التفاعل غير متوفرة (PyQtWebEngine غير مثبت)"))
        self.setLayout(layout)
