# Robotics Assignment — Odometry from Papers to Real Data

## Project
This repository contains the configurations, scripts, experiment logs,
estimated trajectories, and graphs for GenZ-ICP LiDAR odometry.

## Environment
- Operating System: Ubuntu 24.04.5 LTS
- ROS 2: Jazzy
- Dataset: KITTI Odometry Sequence 00
- Input topic: /velodyne_points
- Algorithm: GenZ-ICP

## Repository Contents
- configs/: Parameter configurations.
- scripts/: Supporting ROS scripts.
- logs/: Experiment logs and source version.
- results/: Estimated trajectories, metrics, and graphs.
- report/: Technical report.
- screenshots/: Assignment screenshots.

## Dataset
The KITTI Sequence 00 ROS1 bag is not included because of its large size.

## GenZ-ICP Source
Official source repository:
https://github.com/PRBonn/GenZ-ICP

The exact source commit used is recorded in logs/genz_git_version.txt.

## Full Sequence Experiment
- Scans processed: 4541
- Average frequency: 18 Hz
- Average runtime: 55 ms
- Processing duration: 4 minutes 57 seconds

## Parameter Sensitivity Study
Voxel sizes tested:
- 0.4
- 0.6 (baseline)
- 0.8

The corresponding experiment outputs and graphs are in results/part6/
and results/graphs/.
