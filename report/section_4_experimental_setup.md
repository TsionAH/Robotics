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
