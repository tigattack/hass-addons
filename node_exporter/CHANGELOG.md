# Changelog

## [2.0.2](https://github.com/tigattack/hass-addons/compare/node_exporter-v2.0.1...node_exporter-v2.0.2) (2027-01-02)


### 👷 Continuous Integration

* automate app releases with Release Please ([d3fc6b7](https://github.com/tigattack/hass-addons/commit/d3fc6b727464b6ec1ea6ceb2bc33309b9ba805a3))

## 2.0.1 (2027-01-02)

### 🧹 Miscellaneous Chores

* **deps:** update node_exporter to 1.13.1
* **deps:** update the Home Assistant base image to 3.25

## 2.0.0 (2026-08-02)

### ✨ Features

* migrate from add-on packaging to app packaging
* switch image naming to a single multi-arch image (`ghcr.io/tigattack/app-node-exporter`)
* remove `build.yaml` and move base image selection into `Dockerfile`

## 1.0.0 (2025-11-14)

### ♻️ Code Refactoring

* update launch scripts

## 0.2.0 (2025-11-13)

### 🐛 Bug Fixes

* use options that were defined but unused

## 0.1.0 (2025-11-13)

### ✨ Features

* initial release
