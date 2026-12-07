# Local preview and Render deployment

The existing service URL remains `https://ai-warehouse-shipment-forecasting.onrender.com/`. The [production release report](../reports/production_release_report.md) records the actual release attempt and recovery status. No Render service setting or paid infrastructure was changed by the release agent. Do not infer the deployed revision from this source tree.

## Public runtime

`verify_public_stage.py` validates the reviewed source tree and all approved report contracts, then copies exactly 25 runtime files to a new destination. The runtime includes the three reports, existing manifest, three schemas, public UI modules, launcher/configuration and the existing optional CFS gate/specification. It excludes legacy private-analysis modules and study inputs. Public JSON bytes are copied exactly; Python/config text is normalized to LF.

```console
python -m pip install -r requirements.txt -c deployment/linux-constraints.txt
python -m pip check
python verify_public_stage.py --stage .render-preview
python .render-preview/run_dashboard.py local
```

The stage command refuses an existing destination. Use a fresh build directory rather than overwriting a reviewed stage. The current source scanner excludes Git metadata, the local `.venv` and generated cache/preview directories; these excluded directories are never runtime inputs. It rejects unknown ordinary source files and linked entries.

## Existing Render configuration

`render.yaml` installs requirements under the Linux constraints, runs `pip check`, stages `.render-preview`, and starts `python .render-preview/run_dashboard.py render`. Python is 3.12.10; `PORT` is supplied by Render and must be an integer in 1–65535. Render mode binds `0.0.0.0`; local/preview modes bind loopback. `WIQ_RELEASE_MODE=public`, the `/_stcore/health` endpoint and manual-only auto-deploy setting are retained. No study-path variables or secrets are needed for the ordinary public report.

Streamlit runs headless with static serving disabled, detailed client errors suppressed and usage telemetry disabled. No training/model downloads occur at startup. Port parsing, all routes, public-artifact errors and publication boundaries are tested. Resource observations from a local or emulated environment must not be described as measured Render capacity/latency.

## Reproducible Linux check

```console
python deployment/prepare_linux_context.py NEW_CONTEXT
# Run in a Docker-capable environment:
docker build -t warehouse-iq-research NEW_CONTEXT
docker run --rm -e PORT=18721 warehouse-iq-research python linux_smoke.py --runtime /opt/warehouse-iq
```

The Dockerfile uses the existing digest-pinned official Python 3.12.10 slim Debian image, installs pinned Linux dependencies and runs as UID 10001. The smoke script exercises the real server's health/socket, live WebSocket report and all 13 AppTest routes without private inputs. It verifies excluded assets are not downloadable. The QA script is added by the context builder for testing and is outside the 25 production files.

Docker availability is a host prerequisite; the enhancement audit did not enable host virtualization or install a paid service. The implementation report records the Linux environment actually used for verification. For authorized CFS hosting, consult [the existing release checkpoint](CFS_AREA_COVERAGE_RELEASE.md); public reporting does not bypass it.

The [final independent release-readiness audit](../reports/final_release_readiness_report.md) records the latest corrections, executed checks and remaining verification limits.
