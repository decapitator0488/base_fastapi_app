import argparse
import logging


def _init_http_service(self):
    import uvicorn

    from apps.main.app import fastapi_app

    self._config = uvicorn.Config(
        app=fastapi_app,
        host=self._additional_prop.api_interface,
        port=11225,
        log_level=logging.DEBUG,
        access_log=True,
        workers=1,
        reload=False,
        proxy_headers=True,
    )

    self._server = uvicorn.Server(
        self._config,
    )


def main():
    parser = argparse.ArgumentParser(description="BLOB STORAGE main process")

    parser.add_argument("--config", help="path for config file")
    parser.add_argument("--port", help="port for ctl", type=int)
    args = parser.parse_args()



if __name__ == "__main__":
    main()

