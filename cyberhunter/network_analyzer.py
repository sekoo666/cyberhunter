# network_analyzer.py

import networkx as nx
import matplotlib.pyplot as plt
import logging
import os

class NetworkAnalyzer:
    """
    بناء مخطط علاقات بسيط لنتائج OSINT.
    """

    def __init__(self, output_folder="graphs"):
        self.output_folder = output_folder
        os.makedirs(self.output_folder, exist_ok=True)

    def build_graph(self, target_name, results):
        """
        ينشئ رسمًا بيانيًا بسيطًا:
         - عقدة مركزية هي target_name
         - عقد لكل حساب تم العثور عليه
         - علاقات بينهما
        """
        G = nx.Graph()
        G.add_node(target_name)

        # أمثلة: إذا اكتشفنا حسابات في قسم "social_media"
        social_items = results.get("social_media", [])
        for item in social_items:
            profile_url = item.get("url") or item.get("link")
            if profile_url:
                G.add_node(profile_url)
                G.add_edge(target_name, profile_url)

        # يمكن توسيع التحليل لعناصر أخرى (مثل الدومينات أو الأشخاص الآخرين)
        return G

    def draw_graph(self, G, filename="network.png"):
        """
        يرسم المخطط ويحفظه في ملف.
        """
        try:
            plt.figure(figsize=(8, 6))
            pos = nx.spring_layout(G, k=0.5)
            nx.draw(G, pos, with_labels=True, node_color='skyblue', edge_color='gray', font_size=8)
            out_path = os.path.join(self.output_folder, filename)
            plt.savefig(out_path)
            plt.close()
            return out_path
        except Exception as e:
            logging.error(f"Error drawing graph: {e}")
            return None
