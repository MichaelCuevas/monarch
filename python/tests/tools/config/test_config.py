# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under the BSD-style license found in the
# LICENSE file in the root directory of this source tree.

# pyre-strict

import shutil
import tempfile
import unittest
from pathlib import Path

from monarch.tools.components import hyperactor

from monarch.tools.config import Config
from monarch.tools.config.workspace import Workspace


class TestConfig(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp(prefix="TestConfig_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir)

    def test_workspace_is_None(self) -> None:
        with self.assertWarns(FutureWarning):
            config = Config(workspace=None)  # pyre-ignore[6] BC testing
        self.assertDictEqual({}, config.workspace.dirs)
        self.assertIsNone(config.workspace.env)

    def test_PYTHONPATH(self) -> None:
        appdef = hyperactor.host_mesh()

        config = Config(
            appdef=appdef,
            workspace=Workspace(
                dirs=[
                    self.tmpdir / "torch",
                    self.tmpdir / "torchtitan",
                ]
            ),
        )

        for role in appdef.roles:
            self.assertEqual(role.env["PYTHONPATH"], config.workspace.get_PYTHONPATH())
