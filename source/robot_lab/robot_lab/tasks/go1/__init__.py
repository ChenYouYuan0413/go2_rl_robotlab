# Copyright (c) 2024-2025 Ziqi Fan
# SPDX-License-Identifier: Apache-2.0

"""Go1 locomotion task registration."""

import gymnasium as gym
from isaaclab_tasks.utils import import_packages


gym.register(
    id="RobotLab-Go1-v0",
    entry_point="robot_lab.tasks.go1.env.go1_env:Go1Env",
    disable_env_checker=True,
    kwargs={
        "env_cfg_entry_point": f"{__name__}.env_cfg:Go1EnvCfg",
        "rsl_rl_cfg_entry_point": f"{__name__}.rsl_rl_cfg:MoECTSRunnerCfg",
    },
)


_BLACKLIST_PKGS = ["utils"]
import_packages(__name__, _BLACKLIST_PKGS)
