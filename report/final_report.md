Odometry assignment, report version 2

# 1. Introduction

Odometry is the process of estimating a robot's motion over time using measurements from onboard sensors. It is fundamental to mobile robotics because it supports localization, mapping, and navigation. This report examines visual odometry, LiDAR odometry, and two recent approaches: GenZ-ICP and Point-LIO. It summarizes the selected research papers, reproduces GenZ-ICP using KITTI Sequence 00, evaluates its trajectory against ground truth, and compares the experimental results with published findings. A parameter sensitivity study is also included to investigate how voxel size affects trajectory accuracy and processing performance.

# 2. Background: How Odometry Works

## 2.1 Visual Odometry

Visual odometry (VO) estimates a robot's motion by analyzing consecutive images captured by a camera. Its processing pipeline begins by acquiring image frames and detecting visual features such as corners, edges, or distinctive image patterns. These features are then matched between consecutive frames to identify how the observed scene has changed. The system estimates the camera's relative motion from the matched features using geometric relationships. Depending on the camera configuration, this can involve estimating rotation and translation from feature correspondences or triangulating 3D points. The estimated motion is accumulated over time to produce a trajectory.

Visual odometry can operate with a monocular camera, a stereo camera, or a depth camera. Monocular systems generally cannot determine absolute metric scale from images alone without additional information, while stereo and depth cameras can provide scale through depth measurements.

A major source of error is inaccurate feature detection or matching. Changes in illumination, motion blur, repetitive textures, dynamic objects, and limited visual texture can make reliable feature tracking difficult. Small errors in successive motion estimates accumulate over time, producing trajectory drift. An inertial measurement unit (IMU) can complement visual odometry by providing high-frequency angular velocity and acceleration measurements. Sensor fusion helps estimate motion during temporary visual tracking difficulties and can improve motion prediction between camera frames.

**Failure case — glass-walled corridor:** A glass-walled corridor can cause visual odometry to fail because glass surfaces may be transparent or reflective. The camera may observe reflections of objects behind or beside the robot rather than stable features on the glass itself. These reflections can move as the camera moves, creating misleading feature correspondences. Transparent sections may also provide few reliable visual features. Consequently, feature matching can become unreliable, causing inaccurate motion estimates or tracking loss.

## 2.2 LiDAR Odometry

LiDAR odometry estimates a robot's motion by processing three-dimensional point clouds measured by a Light Detection and Ranging (LiDAR) sensor. A LiDAR emits laser pulses and measures their return times to estimate distances to surrounding surfaces. The resulting measurements form a point cloud representing the environment.

The processing pipeline starts by acquiring a point cloud. The system may remove invalid or distant measurements, filter noise, and downsample the points to reduce computation. It then identifies geometric features or uses the point cloud directly to establish correspondences between the current scan and a previous scan or local map. A registration algorithm, such as Iterative Closest Point (ICP), estimates the rotation and translation that best align the point clouds. This relative motion estimate is accumulated to construct the robot's trajectory and, in mapping systems, update the surrounding map.

LiDAR odometry can be affected by measurement noise, moving objects, sparse point clouds, and environments with insufficient geometric structure. For example, a long corridor with similar walls may provide limited information about motion along its length. Errors in scan registration can accumulate over successive measurements, resulting in trajectory drift. An IMU can complement LiDAR by providing high-frequency motion measurements, helping compensate for movement during a scan and improving state prediction between LiDAR updates. LiDAR-inertial systems combine geometric measurements with inertial information to improve robustness.

**Failure case — glass-walled corridor:** Glass can be difficult for LiDAR because laser energy may pass through transparent surfaces, reflect away from the sensor, or produce weak and inconsistent returns. As a result, the point cloud may contain missing measurements or returns from objects behind the glass. These measurements can create an incomplete or misleading representation of the corridor. If the remaining geometric information is insufficient for reliable scan matching, the estimated motion may become inaccurate or drift. The exact effect depends on the glass properties, LiDAR wavelength, incidence angle, and sensor design.

## 2.3 Role of the IMU

An inertial measurement unit contains accelerometers and gyroscopes. Accelerometers measure specific force, while gyroscopes measure angular velocity. These measurements are available at a higher frequency than many camera and LiDAR measurements, making an IMU useful for estimating motion between sensor frames or scans.

However, inertial estimates are affected by sensor noise and bias. Integrating these measurements over time causes errors to accumulate. Therefore, an IMU is commonly combined with visual or LiDAR measurements rather than used alone for long-term accurate odometry. Sensor fusion allows the complementary strengths of the sensors to improve motion estimation.
# 3. The Two Papers

## 3.1 Paper 1: GenZ-ICP

**Title:** GenZ-ICP: Generalizable and Degeneracy-Robust LiDAR Odometry Using an Adaptive Weighting  
**Authors:** Daehan Lee, Hyungtae Lim, and Soohee Han  
**Publication:** IEEE Robotics and Automation Letters, Volume 10, Issue 1, January 2025, pp. 152–159.

| Field | Answer |
|---|---|
| Problem addressed | Conventional LiDAR odometry methods often rely on one geometric error metric. Point-to-point matching can be less accurate in structured environments, while point-to-plane matching can be unreliable when surface normals are estimated from irregular or noisy point clouds. These weaknesses can cause inaccurate motion estimates in different environments, especially geometrically degenerate corridors. |
| Method, in 4 to 6 steps | **S1:** Receive a LiDAR scan and transform it into the map frame using the previous pose estimate. **S2:** Establish correspondences between the current scan and the local map. **S3:** Classify correspondence pairs as planar or non-planar using the distribution of neighbouring points and local surface variation. **S4:** Apply point-to-plane residuals to planar correspondences and point-to-point residuals to non-planar correspondences. **S5:** Calculate an adaptive weight from the proportion of planar correspondences and combine the two residual types. **S6:** Solve the optimization problem, update the pose and local map, and repeat until convergence. |
| Sensors and datasets | LiDAR only. The experiments use Newer College, MulRan, KITTI Odometry, Ground-Challenge, SubT-MRS, and HILTI-Oxford datasets. |
| Metric | Relative pose error (RPE) and absolute pose error (APE) are used depending on the dataset. The KITTI benchmark reports relative translational error (RTE) as a percentage. |
| Main result, with its table and page | Table III, KITTI Odometry benchmark, reports 0.51% relative translational error for GenZ-ICP over sequences 00–10. It achieved the second-best result in this comparison, behind KISS-ICP, while outperforming the listed complete SLAM systems. |
| One limitation the authors state | The authors identify improving robustness against aggressive motion as future work. They propose extending GenZ-ICP into a LiDAR-inertial odometry framework. |
| Read in full | yes |

## 3.2 Paper 2: Point-LIO

**Title:** Point-LIO: Robust High-Bandwidth Light Detection and Ranging Inertial Odometry  
**Authors:** Dongjiao He, Wei Xu, Nan Chen, Fanze Kong, Chongjian Yuan, and Fu Zhang  
**Publication:** Advanced Intelligent Systems, 2023, Volume 5, Article 2200459.

| Field | Answer |
|---|---|
| Problem addressed | Conventional frame-based LiDAR-inertial odometry processes accumulated scans at the scan rate. This introduces motion distortion and limits the frequency of state updates. Such systems can also experience problems when rapid robot motion causes IMU measurements to saturate. |
| Method, in 4 to 6 steps | **S1:** Receive individual LiDAR points and IMU measurements with their respective sampling times. **S2:** Use a stochastic-process-augmented kinematic model to represent the robot motion and treat IMU measurements as system outputs. **S3:** Predict the system state using the motion model. **S4:** Fuse each LiDAR point with the predicted state using a tightly coupled on-manifold extended Kalman filter. **S5:** Update the state and map point by point, producing high-frequency odometry while reducing in-frame motion distortion. |
| Sensors and datasets | LiDAR and IMU. The benchmark evaluation uses 12 sequences from four public datasets: LILI, UTBM, ULHK, and LIO-SAM. |
| Metric | RMSE of average translation error for sequences with ground-truth trajectories, and end-to-end drift for sequences that start and finish at the same location. Processing time is also measured. |
| Main result, with its table and page | Table 5, journal page 15, compares RMSE in metres against FAST-LIO2 and other LiDAR-inertial methods. Point-LIO achieves the lowest RMSE in four of the five listed sequences: UTBM 8, UTBM 9, UTBM 10, and ULHK 4. Its reported values are 23.77 m, 26.35 m, 15.70 m, and 2.17 m respectively. |
| One limitation the authors state | The authors report a larger drift on the LILI 8 sequence than LILI-OM and FAST-LIO2. They explain that Point-LIO uses the same parameters across sequences, whereas LILI-OM tunes parameters for its individual sequences. This demonstrates that a single parameter configuration may not perform equally well on every dataset. |
| Read in full | yes |

## 3.3 Benchmark sequence selection

The two papers do not report results on a common benchmark sequence. GenZ-ICP evaluates the KITTI Odometry dataset, whereas Point-LIO evaluates LILI, UTBM, ULHK, and LIO-SAM sequences.

Therefore, KITTI Odometry Sequence 00 was selected for the replication experiment because it is a benchmark used by GenZ-ICP, the method implemented in this project. Point-LIO is included in the paper analysis and method comparison, but it was not experimentally replicated in this project.
# 4. Experimental Setup

## 4.1 Hardware and Software Environment

The GenZ-ICP experiments were performed on an HP Pavilion laptop running Ubuntu 24.04.5 LTS. The hardware and software environment used for the experiments is summarized below.

| Component | Specification |
|---|---|
| Laptop | HP Pavilion |
| Processor | 11th Gen Intel Core i5-1135G7 @ 2.40 GHz |
| Logical CPUs | 8 |
| RAM | 15 GiB |
| Graphics | Intel Iris Xe integrated graphics |
| Operating system | Ubuntu 24.04.5 LTS |
| ROS distribution | ROS 2 Jazzy |
| Python | Python 3.12 |
| Odometry algorithm | GenZ-ICP |
| GenZ-ICP source commit | `ba0e648f7f38d5fb266a6d48b2b0dd21dfe6778d` |
| Source commit date | 2026.12.10 |

GenZ-ICP was installed in a Python virtual environment using an editable installation. Its ROS 2 package was built in the assignment workspace using a Release configuration.

## 4.2 Dataset and Sensor Configuration

The experiment used KITTI Odometry Sequence 00, provided as a ROS 1 bag file named `00.bag`. The LiDAR point-cloud data was available on the `/velodyne_points` topic, with message type `sensor_msgs/msg/PointCloud2`.

The bag contained 4,541 point-cloud messages. The point clouds included the spatial coordinates (x, y, z) and intensity values. No IMU topic or per-point timestamps were available in the input data.

The KITTI ground-truth poses were obtained separately from the KITTI odometry ground-truth archive. The estimated trajectory and ground-truth trajectory both contained 4,541 poses, allowing full-sequence evaluation.

## 4.3 GenZ-ICP Configuration

The experiment used the supplied KITTI pre-tuned configuration file:

`genz_icp/config/pretuned/kitti.yaml`

The configuration included the following main parameters:

| Parameter | Value |
|---|---:|
| Deskew | False |
| Minimum range | 5.0 m |
| Maximum range | 100.0 m |
| Voxel size | 0.6 m |
| Desired voxelized points | 3000 |
| Planarity threshold | 0.18 |
| Maximum points per voxel | 3 |
| Initial adaptive threshold | 2.0 |
| Minimum motion threshold | 0.1 |
| Maximum registration iterations | 100 |
| Convergence criterion | 0.0001 |

The original KITTI configuration was used for the main full-sequence experiment without changing its parameter values. Deskewing was disabled because the available point-cloud messages did not contain the per-point timing information needed for motion compensation.

The main experiment processed the complete sequence using the `/velodyne_points` topic. The same baseline voxel size of 0.6 m was later used as the reference configuration in the parameter sensitivity study.

## 4.4 Execution and Visualization Setup

The full-sequence experiment was executed using the GenZ-ICP pipeline with the KITTI configuration and the ROS 1 bag as input. The pipeline generated estimated poses in KITTI, TUM, and NumPy formats, together with experiment metrics and the configuration used.

For visualization, the ROS 2 GenZ-ICP odometry node was launched with visualization enabled. A supporting publisher script provided the point-cloud data to the ROS 2 node, allowing the estimated trajectory and local point-cloud map to be viewed in RViz.

The RViz visualization included the local map, planar points, non-planar points, odometry, and estimated trajectory. The fixed frame was set to `odom`.

## 4.5 Setup Challenges and Solutions

One setup challenge was the difference between the ROS 1 format of the original KITTI bag and the ROS 2 environment used for visualization. An attempted ROS 1-to-ROS 2 bag conversion encountered a disk-space limitation. Rather than repeating the conversion, the original bag was retained and used through the available bag-reading and publishing workflow.

A second consideration was the absence of IMU data and per-point timestamps. Consequently, the experiment used LiDAR-only odometry and disabled deskewing. This limitation was documented rather than assuming unavailable sensor information.

After building the ROS 2 package and configuring the Python environment, the pipeline successfully processed all 4,541 scans. The resulting trajectory was then compared with the KITTI ground truth using the `evo` evaluation tools.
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

![](../results/graphs/ate_trajectory_map.png)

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

![](../results/graphs/rpe_trajectory_map.png)

## 5.3 Estimated Trajectory Visualization

The estimated trajectory was also visualized using RViz. The visualization displayed the LiDAR point cloud, local map, planar and non-planar points, odometry, and the accumulated trajectory.

The trajectory visualization provided a qualitative view of the mapping and odometry process. It complemented the numerical APE and RPE evaluation by showing the estimated path and the evolving local point-cloud map.

**Figure 5.3: GenZ-ICP trajectory and point-cloud map in RViz.**

![](../results/graphs/rviz_screenshot.jpg)

The trajectory was additionally plotted using the `evo_traj` tool. The generated trajectory plots are available in the repository under `results/graphs/`.

## 5.4 Results Summary

The experiment demonstrated that GenZ-ICP could process the complete KITTI Sequence 00 dataset using the available laptop hardware and the supplied KITTI configuration.

The system processed all 4,541 scans and generated a complete estimated trajectory. The evaluation produced an APE RMSE of 3.6199 m and an RPE RMSE of 1.2165 m for consecutive frames.

These results provide the baseline for the discussion and comparison with the results reported in the GenZ-ICP paper. The next section examines possible reasons for differences between the reproduced experiment and the published results.
# 6. Discussion and Comparison with the Published Paper

## 6.1 Comparison with the Published GenZ-ICP Results

The GenZ-ICP paper evaluates the proposed method on several datasets, including Newer College, MulRan, KITTI, Ground-Challenge, and SubT-MRS. The authors report that GenZ-ICP achieves competitive results across different environments and is particularly effective in corridor-like environments where conventional LiDAR odometry methods may experience degeneracy.

For the KITTI odometry dataset, Table III of the paper reports a relative translational error of 0.51% for GenZ-ICP, averaged over sequences 00–10. The paper identifies this as the second-best result among the listed odometry methods, slightly behind KISS-ICP at 0.50%.

In this assignment, GenZ-ICP was evaluated on KITTI Sequence 00. The full sequence contained 4,541 scans and produced an APE RMSE of 3.6199 m and an RPE RMSE of 1.2165 m.

These results cannot be directly compared numerically with the paper's 0.51% result because the evaluation metrics and reporting formats differ. The paper reports relative translational error as a percentage over multiple KITTI sequences, whereas this experiment reports absolute and consecutive-frame relative translational errors in metres for one sequence.

Nevertheless, the experiment successfully reproduced the operation of the released GenZ-ICP implementation on real KITTI LiDAR data and generated a complete trajectory for evaluation.

## 6.2 Possible Reasons for Differences

Several factors may explain differences between the reproduced experiment and the published evaluation.

**Different evaluation metrics:** The paper's KITTI result is reported as relative translational error in percentage form. This experiment uses APE and RPE in metres. A direct numerical comparison would therefore be misleading.

**Dataset coverage:** The published result covers KITTI sequences 00–10, while this reproduction evaluates only Sequence 00. Performance on one sequence does not necessarily represent performance across the complete benchmark.

**Hardware differences:** The experiment was performed on a laptop with an Intel Core i5-1135G7 processor and 15 GiB of RAM. Differences in computing hardware can affect processing speed and may also influence experimental conditions.

**Sensor and input information:** The available ROS bag contained LiDAR point clouds but no IMU topic or per-point timestamps. Deskewing was therefore disabled. Differences in sensor data and preprocessing can affect the resulting trajectory.

**Configuration and execution conditions:** The main experiment used the released KITTI pre-tuned configuration. Differences in software versions, input data preparation, and execution conditions can also affect reproducibility.

## 6.3 Strengths and Limitations Observed

The experiment demonstrated several practical strengths of GenZ-ICP. It processed all 4,541 scans, generated a complete estimated trajectory, and provided outputs that could be evaluated against ground truth. Its adaptive use of point-to-plane and point-to-point residuals is designed to improve robustness across different geometric environments.

However, the experiment also has limitations. Only one KITTI sequence was evaluated, and the available input did not include IMU measurements or per-point timing information. The measured APE also indicates that the estimated trajectory deviated from the ground truth over the full route.

The results should therefore be interpreted as a reproduction of the released LiDAR odometry pipeline on one benchmark sequence, rather than a complete reproduction of every experiment in the original paper.

## 6.4 Overall Discussion

The implementation and evaluation confirm that GenZ-ICP can be executed on the available Ubuntu and ROS 2 environment using the provided KITTI configuration. The complete sequence was processed, the estimated trajectory was visualized, and quantitative APE and RPE measurements were obtained.

Although the experiment does not reproduce the full multi-sequence evaluation reported in the paper, it provides a practical demonstration of the method using real LiDAR data and establishes a baseline for further parameter analysis.
# 7. Comparison of GenZ-ICP and Point-LIO

This section compares GenZ-ICP and Point-LIO using the results and information reported in their respective papers, together with the GenZ-ICP experiment conducted in this assignment. Point-LIO was not experimentally run because the available KITTI ROS bag did not contain the IMU measurements required by the method.

## 7.1 Method Comparison

| Aspect | GenZ-ICP | Point-LIO |
|---|---|---|
| Odometry type | LiDAR odometry | LiDAR-inertial odometry |
| Required sensors | 3D LiDAR | 3D LiDAR and IMU |
| Main approach | Adaptive combination of point-to-plane and point-to-point registration errors | Point-by-point tightly coupled LiDAR-inertial estimation using an iterated error-state Kalman filter |
| Main objective | Robust LiDAR odometry in general and geometrically degenerate environments | High-bandwidth state estimation and robustness during rapid motion and IMU saturation |
| Published datasets | Newer College, MulRan, KITTI, Ground-Challenge, SubT-MRS, and Hilti-Oxford | LILI, UTBM, ULHK, and LIO-SAM benchmark sequences, together with additional motion experiments |
| Published accuracy result | 0.51% relative translational error averaged over KITTI sequences 00–10 | Evaluated using trajectory error metrics on multiple sequences; performance varies by dataset and sequence |
| Runtime | The assignment run averaged 55 ms per scan on the test laptop | The paper reports an average total processing time of approximately 20.27 ms per scan in its benchmark timing comparison |
| Hardware | Assignment experiment: Intel Core i5-1135G7, 15 GiB RAM | Benchmark platform: DJI Manifold 2-C7, Intel i7-8550U quad-core CPU, 8 GB RAM |
| Main limitation | LiDAR-only estimation can be affected by insufficient geometric constraints and accumulated drift | Requires synchronized LiDAR and IMU information; performance can vary across datasets and parameter settings |

## 7.2 Accuracy and Runtime Interpretation

The GenZ-ICP paper reports 0.51% relative translational error on KITTI sequences 00–10. In this assignment, the reproduced experiment on Sequence 00 produced an APE RMSE of 3.6199 m and an RPE RMSE of 1.2165 m.

These values should not be compared directly because the published KITTI result is a percentage-based relative translational error over multiple sequences, while the reproduced experiment reports absolute and consecutive-frame relative errors in metres.

Point-LIO was evaluated on different datasets and uses both LiDAR and IMU measurements. Its published benchmark reports an average total processing time of approximately 20.27 ms per scan. This is a result from the paper's hardware platform and should not be interpreted as a direct runtime comparison with the GenZ-ICP laptop experiment.

The two methods therefore demonstrate different design priorities. GenZ-ICP focuses on robust LiDAR registration in environments with weak geometric constraints, whereas Point-LIO uses high-rate inertial information to update the state estimate at individual LiDAR point times.

## 7.3 Parameters a User Must Tune

The GenZ-ICP KITTI configuration used in this assignment contains 11 configurable entries: three data parameters, four mapping parameters, two adaptive-threshold parameters, and two registration parameters.

For Point-LIO, the paper explicitly lists seven benchmark configuration settings: local map size, temporal downsampling ratio, spatial downsampling resolution, two ikd-Tree rebalancing thresholds, the subtree rebuilding threshold, and LiDAR measurement noise. This is a count of the benchmark settings explicitly listed in the paper, not necessarily every parameter exposed by the implementation.

| Method | Number of listed configuration parameters/settings |
|---|---:|
| GenZ-ICP | 11 |
| Point-LIO | 7 |

The number of parameters alone does not determine how difficult a method is to configure. The type of sensor, dataset characteristics, motion conditions, and interactions between parameters also affect the tuning process.

## 7.4 Failure Cases and Practical Considerations

GenZ-ICP is designed to reduce registration problems in degenerate environments, such as long corridors, by adapting the contribution of point-to-plane and point-to-point residuals. Nevertheless, LiDAR-only odometry can still accumulate drift, particularly when the available geometry provides insufficient constraints.

Point-LIO addresses different challenges by incorporating IMU measurements and updating the state at individual LiDAR point times. The paper also discusses variation in performance across benchmark sequences. For example, the use of common parameters across datasets can lead to weaker results on some sequences, illustrating the importance of dataset characteristics and parameter selection.

For this assignment, Point-LIO could not be tested on the available KITTI bag because it did not contain an IMU topic. Therefore, the Point-LIO discussion is based on the published paper rather than a direct implementation comparison.

## 7.5 Overall Comparison

GenZ-ICP and Point-LIO address LiDAR-based odometry from different perspectives. GenZ-ICP improves the robustness of geometric registration without requiring an IMU, making it suitable for LiDAR-only datasets such as the one used in this assignment. Point-LIO combines LiDAR and inertial measurements to provide high-bandwidth state estimation, particularly under rapid motion.

The experiments in this assignment demonstrate the practical execution and evaluation of GenZ-ICP. Point-LIO provides a useful comparison of a tightly coupled LiDAR-inertial approach, although a direct experimental comparison would require a dataset containing both LiDAR and IMU measurements.
# 8. Conclusion

This assignment examined visual and LiDAR odometry, reviewed the GenZ-ICP and Point-LIO research papers, and reproduced the GenZ-ICP LiDAR odometry pipeline using real KITTI data.

The GenZ-ICP implementation was successfully configured and executed in an Ubuntu 24.04.5 and ROS 2 Jazzy environment. The complete KITTI Odometry Sequence 00, containing 4,541 LiDAR scans, was processed. The resulting trajectory was visualized in RViz and evaluated against the ground-truth poses using the APE and RPE metrics.

The full-sequence evaluation produced an APE RMSE of 3.6199 m and an RPE RMSE of 1.2165 m for consecutive frames. These measurements provided a quantitative assessment of the reproduced system on the selected sequence.

An additional parameter sensitivity study investigated the effect of changing the voxel size from the baseline value of 0.6 m to 0.4 m and 0.8 m. On the first 1,000 frames, the 0.8 m configuration achieved the lowest ATE RMSE among the tested configurations, while the RPE results remained nearly unchanged. This demonstrates that parameter selection can affect trajectory performance and processing speed.

The study also highlighted practical limitations, including the absence of IMU measurements and per-point timestamps in the available bag. Point-LIO was therefore reviewed and compared through its published results rather than experimentally reproduced using this dataset.

Overall, the assignment provided practical experience in understanding LiDAR odometry, reproducing a research implementation, visualizing estimated trajectories, evaluating odometry accuracy, and studying the influence of algorithm parameters.


# References

1. D. Lee, H. Lim, and S. Han, “GenZ-ICP: Generalizable and Degeneracy-Robust LiDAR Odometry Using an Adaptive Weighting,” *IEEE Robotics and Automation Letters*, vol. 10, no. 1, pp. 152–159, 2025.

2. D. He, W. Xu, N. Chen, F. Kong, C. Yuan, and F. Zhang, “Point-LIO: Robust High-Bandwidth Light Detection and Ranging Inertial Odometry,” *Advanced Intelligent Systems*, vol. 5, 2200459, 2023. doi: 10.1002/aisy.202200459.

3. A. Geiger, P. Lenz, C. Stiller, and R. Urtasun, “Vision meets Robotics: The KITTI Dataset,” *The International Journal of Robotics Research*, vol. 32, no. 11, pp. 1231–1237, 2013.

4. M. Grupp, “evo: Python package for the evaluation of odometry and SLAM,” 2017. Available: https://github.com/MichaelGrupp/evo.

# Additional analysis: sensitivity study
## B.1 Objective

This experiment investigates how changing the voxel size parameter affects the performance of GenZ-ICP LiDAR odometry. Voxel size controls the spatial resolution used during point-cloud voxelization. Three configurations were evaluated: 0.4 m, 0.6 m, and 0.8 m. The original KITTI configuration uses 0.6 m as the baseline.

The purpose was to examine the effect of voxel size on trajectory accuracy and processing performance while keeping the other configuration parameters unchanged.

## B.2 Experimental setup

All three configurations were evaluated using the first 1,000 LiDAR scans from KITTI Odometry Sequence 00. The corresponding first 1,000 ground-truth poses were used for evaluation.

The configurations were:

- Experiment 1: voxel size = 0.4 m.
- Baseline: voxel size = 0.6 m.
- Experiment 2: voxel size = 0.8 m.

The ATE and RPE calculations used the same evaluation settings for all configurations. Both metrics were evaluated using SE(3) Umeyama alignment without scale correction. ATE measures global trajectory translation error, while RPE was calculated using consecutive frame pairs with a delta of one frame.


### Figure B.1: Trajectory comparison

![](../results/graphs/part6_comparison_trajectories.png)

The three estimated trajectories follow similar overall paths during the first 1,000 scans. This indicates that changing voxel size did not produce a major visible change in the overall trajectory shape.

## B.3 Accuracy results

### Absolute Trajectory Error (ATE)

| Configuration | Voxel size (m) | Mean (m) | RMSE (m) | Maximum (m) |
|---|---:|---:|---:|---:|
| Experiment 1 | 0.4 | 0.610445 | 0.665714 | 1.189022 |
| Baseline | 0.6 | 0.603398 | 0.660478 | 1.171257 |
| Experiment 2 | 0.8 | 0.574725 | 0.624715 | 1.071705 |

The 0.8 m configuration achieved the lowest ATE RMSE, approximately 5.4% lower than the baseline. The 0.4 m configuration produced a slightly higher ATE RMSE than the baseline.

### Relative Pose Error (RPE)

| Configuration | Voxel size (m) | Mean (m) | RMSE (m) | Maximum (m) |
|---|---:|---:|---:|---:|
| Experiment 1 | 0.4 | 1.007943 | 1.058775 | 1.536061 |
| Baseline | 0.6 | 1.008014 | 1.058851 | 1.530644 |
| Experiment 2 | 0.8 | 1.008171 | 1.058975 | 1.538325 |

The RPE RMSE values are nearly identical across all three configurations. This indicates that changing voxel size had very little effect on the measured consecutive-frame relative translation error in this experiment.

## B.4 Processing performance

| Configuration | Voxel size (m) | Average frequency (Hz) | Average runtime (ms) |
|---|---:|---:|---:|
| Experiment 1 | 0.4 | 15 | 63 |
| Baseline | 0.6 | 18 | 55 |
| Experiment 2 | 0.8 | 21 | 48 |

The 0.8 m configuration had the highest measured processing frequency and lowest average runtime. The 0.4 m configuration was the slowest.

The baseline timing was obtained from the full-sequence run, whereas the other two timing measurements came from their 1,000-scan experiments. Therefore, runtime differences should be interpreted as indicative rather than as a perfectly controlled benchmark.

### Figure B.2: Accuracy and processing-time comparison

![](../results/graphs/part6_metrics_comparison.png)

The 0.8 m configuration achieved the lowest ATE RMSE and the lowest measured processing time. RPE RMSE remained nearly constant across all three configurations. The runtime comparison should be interpreted cautiously because the baseline and modified configurations were not measured under identical run conditions.


## B.5 Discussion

The results show that voxel size influenced both global trajectory error and processing performance. Among the tested configurations, 0.8 m achieved the lowest ATE RMSE and the highest measured processing frequency. The 0.4 m configuration was slower and had slightly higher ATE RMSE than the baseline.

In contrast, RPE remained almost unchanged. This suggests that the tested voxel-size changes affected global trajectory consistency more noticeably than consecutive-frame relative translation accuracy.

These results do not establish that 0.8 m is universally the best voxel size. The evaluation covered only the first 1,000 scans of KITTI Sequence 00, and the runtime measurements were not collected under fully identical run conditions. Further experiments on additional sequences and with repeated runs would be needed to establish a more general conclusion.

## B.6 Conclusion

The sensitivity study demonstrates that the voxel size parameter affects GenZ-ICP's measured performance. For the tested section of KITTI Sequence 00, the 0.8 m configuration provided the best ATE RMSE and fastest measured processing, while all three configurations produced nearly identical RPE results. This illustrates the trade-off between point-cloud resolution, trajectory accuracy, and computational performance.
