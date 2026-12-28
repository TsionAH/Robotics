Date: 2026-12-27
Experiment: GenZ-ICP initial LiDAR test
Dataset: KITTI Sequence 00 (ROS1 bag)
Input: 00.bag
Topic: /velodyne_points
Configuration: kitti.yaml
Scans processed: 100
Average frequency: 25 Hz
Average runtime: 40 ms
Processing speed: 18.94 frames/s
Result: Successful
Notes: Direct ROS1 bag processing worked without conversion.

Date: 2026-12-27
Experiment: GenZ-ICP full KITTI Sequence 00
Algorithm: LiDAR-only odometry
Input: 00.bag
Topic: /velodyne_points
Configuration: kitti.yaml
Total scans processed: 4541
Average frequency: 18 Hz
Average runtime: 55 ms
Processing duration: 4 minutes 57 seconds
Trajectory format: KITTI, TUM, NumPy
Trajectory lines: 4541
Result: Successful

Date: 2026-12-28
Experiment: GenZ-ICP voxel-size sensitivity study
Dataset: KITTI Sequence 00 (first 1000 scans)
Topic: /velodyne_points

Baseline:
Voxel size: 0.6
Average frequency: 18 Hz
Average runtime: 55 ms
Trajectory path length: 713.415 m

Experiment 1:
Voxel size: 0.4
Average frequency: 15 Hz
Average runtime: 63 ms
Trajectory path length: 713.376 m

Experiment 2:
Voxel size: 0.8
Average frequency: 21 Hz
Average runtime: 48 ms
Trajectory path length: 713.559 m

Result: All three configurations processed 1000 scans successfully.
Observation: The 0.8 voxel configuration had the highest measured
processing frequency in these experiments.
Note: Path length is not an accuracy metric. Ground-truth comparison
is required to assess trajectory accuracy.
## Full Sequence Evaluation — KITTI Sequence 00

Ground-truth poses were obtained from the KITTI Odometry ground-truth archive. Both the estimated and reference trajectories contained 4,541 poses.

### Absolute Pose Error (ATE)

- Pose relation: Translation
- Alignment: SE(3) Umeyama alignment
- Scale correction: Disabled
- Mean ATE: 3.2130 m
- Median ATE: 2.7741 m
- RMSE ATE: 3.6199 m
- Maximum ATE: 7.7031 m

### Relative Pose Error (RPE)

- Pose relation: Translation
- Relative interval: 1 frame
- Pair selection: Consecutive pairs
- Alignment: SE(3) Umeyama alignment
- Scale correction: Disabled
- Mean RPE: 1.1555 m
- Median RPE: 1.1980 m
- RMSE RPE: 1.2165 m
- Maximum RPE: 1.8974 m

ATE and RPE plots and numerical result archives are stored in `results/graphs/` and `results/evaluation/`, respectively.
