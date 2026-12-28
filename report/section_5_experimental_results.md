# 5. Experimental Results

## 5.1 Full-Sequence Processing Performance

GenZ-ICP successfully processed all 4,541 LiDAR scans from KITTI Odometry Sequence 00. The full experiment completed in approximately 4 minutes and 57 seconds.

The pipeline reported an average processing frequency of approximately 18 Hz and an average processing runtime of 55 ms per scan.

| Measurement | Result |
|---|---:|
| Dataset | KITTI Sequence 00 |
| Total scans | 4,541 |
| Successfully processed scans | 4,541 |
| Total processing time | 4 min 57 sec |
| Average processing frequency | 18 Hz |
| Average runtime per scan | 55 ms |
| Estimated trajectory length | 3,722.756 m |

The estimated trajectory length describes the distance travelled according to the estimated poses. It is not an accuracy measurement.

## 5.2 Trajectory Evaluation

The estimated trajectory was evaluated against the KITTI ground-truth poses using the `evo` toolkit. Both trajectories contained 4,541 poses. Trajectory alignment was performed before calculating the translational errors.

The Absolute Pose Error (APE) measures the global difference between the estimated trajectory and the ground truth. The Relative Pose Error (RPE) measures the relative motion error between consecutive frames.

### Absolute Pose Error

The full-sequence APE evaluation produced the following results:

| Metric | Translation Error |
|---|---:|
| Maximum | 7.7031 m |
| Mean | 3.2130 m |
| Median | 2.7741 m |
| Minimum | 0.3127 m |
| RMSE | 3.6199 m |
| Standard deviation | 1.6675 m |

The APE RMSE of 3.6199 m indicates the overall translational deviation of the estimated trajectory from the aligned ground truth over the complete sequence.

**Figure 5.1: Absolute Pose Error trajectory comparison.**

Insert the generated APE trajectory plot here:

`results/graphs/ate_trajectory_map.png`

### Relative Pose Error

The RPE evaluation used a consecutive-frame interval (`delta = 1`) to measure relative translational error between successive poses.

| Metric | Translation Error |
|---|---:|
| Maximum | 1.8974 m |
| Mean | 1.1555 m |
| Median | 1.1980 m |
| Minimum | 0.0029 m |
| RMSE | 1.2165 m |
| Standard deviation | 0.3805 m |

The RPE RMSE was 1.2165 m. This result represents the relative translational error between consecutive frames and should not be interpreted as the total trajectory error.

**Figure 5.2: Relative Pose Error trajectory comparison.**

Insert the generated RPE trajectory plot here:

`results/graphs/rpe_trajectory_map.png`

## 5.3 Estimated Trajectory Visualization

The estimated trajectory was also visualized using RViz. The visualization displayed the LiDAR point cloud, local map, planar and non-planar points, odometry, and the accumulated trajectory.

The trajectory visualization provided a qualitative view of the mapping and odometry process. It complemented the numerical APE and RPE evaluation by showing the estimated path and the evolving local point-cloud map.

**Figure 5.3: GenZ-ICP trajectory and point-cloud map in RViz.**

![Figure 5.3: GenZ-ICP trajectory and point-cloud map in RViz](../results/graphs/rviz_screenshot.jpg)

The trajectory was additionally plotted using the `evo_traj` tool. The generated trajectory plots are available in the repository under `results/graphs/`.

## 5.4 Results Summary

The experiment demonstrated that GenZ-ICP could process the complete KITTI Sequence 00 dataset using the available laptop hardware and the supplied KITTI configuration.

The system processed all 4,541 scans and generated a complete estimated trajectory. The evaluation produced an APE RMSE of 3.6199 m and an RPE RMSE of 1.2165 m for consecutive frames.

These results provide the baseline for the discussion and comparison with the results reported in the GenZ-ICP paper. The next section examines possible reasons for differences between the reproduced experiment and the published results.
