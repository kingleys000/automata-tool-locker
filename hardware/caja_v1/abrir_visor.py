"""Sirve los archivos de esta propuesta en http://127.0.0.1:8002/visor/."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

if __name__ == '__main__':
    root=Path(__file__).resolve().parent
    handler=partial(SimpleHTTPRequestHandler,directory=str(root))
    server=ThreadingHTTPServer(('127.0.0.1',8002),handler)
    print('Visor 3D: http://127.0.0.1:8002/visor/',flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
