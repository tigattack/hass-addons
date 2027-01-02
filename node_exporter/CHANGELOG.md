# CHANGELOG

<!-- https://keepachangelog.com -->

## [2.0.1] - 2027-01-02

Changed:

- Update node_exporter to 1.13.1.
- Update the Home Assistant base image to 3.25.

## [2.0.0] - 2026-08-02

Changed:

- Migrated from add-on packaging to app packaging.
- Switched image naming to a single multi-arch image (`ghcr.io/tigattack/app-node-exporter`).
- Removed `build.yaml` and moved base image selection into `Dockerfile`.

## [1.0.0] - 2025-11-14

Changed:

- Update launch scripts

## [0.2.0] - 2025-11-13

Fixed:

- Added logic to use options that were defined but unused

## [0.1.0] - 2025-11-13

- Initial release
