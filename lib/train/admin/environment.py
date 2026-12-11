"""
Environment settings for AquaSOT training.

Defines paths to datasets and other environment-specific settings.
"""

import os


class EnvSettings:
    """Environment settings for training."""

    def __init__(self):
        # Base paths: the repository root, three levels above this file
        self.workspace_dir = os.path.abspath(
            os.path.join(os.path.dirname(__file__), '..', '..', '..'))
        self.data_dir = os.path.join(self.workspace_dir, 'data')

        # AquaSOT dataset paths
        self.aquasot_dir = os.path.join(self.data_dir, 'AquaSOT')

        # Pretrained model paths
        self.pretrained_dir = os.path.join(self.workspace_dir, 'models', 'pretrained')

        # Output paths
        self.output_dir = os.path.join(self.workspace_dir, 'outputs')
        self.checkpoint_dir = os.path.join(self.output_dir, 'checkpoints')
        self.log_dir = os.path.join(self.output_dir, 'logs')


def env_settings():
    """Get environment settings."""
    return EnvSettings()
