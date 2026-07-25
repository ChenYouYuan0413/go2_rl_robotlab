from isaaclab.envs import ManagerBasedRLEnv, ManagerBasedRLEnvCfg

from robot_lab.tasks.go2.manager.action_manager import ActionManagerGo2


class Go1Env(ManagerBasedRLEnv):
    """Go1 environment using the shared ordered action manager."""

    cfg: ManagerBasedRLEnvCfg

    def load_managers(self):
        super().load_managers()
        self.action_manager = ActionManagerGo2(self.cfg.actions, self)
        print("[Go1Env-INFO] Using ordered action manager:", self.action_manager)
