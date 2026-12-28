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
