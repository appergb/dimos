# Copyright 2025-2026 Dimensional Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from pathlib import Path

from dimos.visualization.rerun.constants import RERUN_GRPC_PORT, RERUN_WEB_VIEWER_PORT


def test_dashboard_uses_current_rerun_ports() -> None:
    template = Path(__file__).parent.parent / "templates" / "rerun_dashboard.html"
    html = template.read_text()
    viewer_url = (
        f"http://localhost:{RERUN_WEB_VIEWER_PORT}/?url="
        f"rerun%2Bhttp%3A%2F%2Flocalhost%3A{RERUN_GRPC_PORT}%2Fproxy"
    )

    assert viewer_url in html
