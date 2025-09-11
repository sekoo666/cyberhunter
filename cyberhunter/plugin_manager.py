# plugin_manager.py
import os
import logging

class PluginManager:
    """
    مدير للإضافات (Plugins).
    """
    def __init__(self, plugin_dir="plugins"):
        self.plugin_dir = plugin_dir
        self.plugins = []
    
    def load_plugins(self):
        """
        تحميل الإضافات من المجلد المحدد.
        يجب أن تحتوي الإضافة على دالة run(data) على الأقل.
        """
        if not os.path.exists(self.plugin_dir):
            logging.info("No plugins directory found.")
            return
        for file in os.listdir(self.plugin_dir):
            if file.endswith(".py"):
                try:
                    spec = __import__(f"plugins.{file[:-3]}")
                    if hasattr(spec, "run"):
                        self.plugins.append(spec)
                        logging.info(f"Loaded plugin: {file}")
                except Exception as e:
                    logging.error(f"Failed to load plugin {file}: {e}")
    
    def run_plugins(self, data):
        """
        استدعاء الدالة run في كل إضافة، وتمرير البيانات.
        """
        for plugin in self.plugins:
            try:
                data = plugin.run(data)
            except Exception as e:
                logging.error(f"Error running plugin {plugin}: {e}")
        return data
