# graph_analyzer.py
import logging

try:
    from py2neo import Graph
    neo4j_graph = Graph("bolt://localhost:7687", auth=("neo4j", "password"))
except Exception:
    neo4j_graph = None

class GraphAnalyzer:
    """
    تحليل بياني/رسومي باستخدام Neo4j.
    """
    @staticmethod
    def send_to_neo4j(data):
        if neo4j_graph:
            for key, results in data.items():
                if isinstance(results, list):
                    for item in results:
                        url = item.get('url')
                        if url:
                            try:
                                neo4j_graph.run("MERGE (n:Result {url: $url})", url=url)
                            except Exception as e:
                                logging.error(f"Neo4j error: {e}")
            return "تم تحديث قاعدة بيانات الرسوم البيانية."
        return "اتصال Neo4j غير متوفر."
