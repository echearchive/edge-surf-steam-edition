import os
import sys
import webview

def ruta(archivo):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, archivo)

class Api:
    def alternar_pantalla(self):
        window.toggle_fullscreen()

api = Api()
window = webview.create_window('Surf 2', ruta('index.html'), width=1280, height=720, fullscreen=True, js_api=api)

def activar_atajo(ventana):
    script = """
        function conectarTecla(doc) {
            doc.addEventListener('keydown', function(e) {
                if (e.key === 'F11' || (e.altKey && e.key === 'Enter')) {
                    e.preventDefault();
                    window.parent.pywebview.api.alternar_pantalla();
                }
            }, true);
        }
        conectarTecla(document);
        setInterval(function() {
            document.querySelectorAll('iframe').forEach(function(frame) {
                try {
                    if (frame.contentDocument && !frame.dataset.listo) {
                        conectarTecla(frame.contentDocument);
                        frame.dataset.listo = '1';
                    }
                } catch(e) {}
            });
        }, 500);
    """
    ventana.evaluate_js(script)

webview.start(activar_atajo, window, http_server=True)
