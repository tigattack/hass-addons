# Changelog

## [2.0.2](https://github.com/tigattack/hass-addons/compare/smartctl_exporter-v2.0.1...smartctl_exporter-v2.0.2) (2027-01-02)


### 👷 Continuous Integration

* automate app releases with Release Please ([d3fc6b7](https://github.com/tigattack/hass-addons/commit/d3fc6b727464b6ec1ea6ceb2bc33309b9ba805a3))

## 2.0.1 (2027-01-02)

### 🧹 Miscellaneous Chores

* **deps:** update smartctl_exporter to 0.15.0
* **deps:** update the Home Assistant base image to 3.25

## 2.0.0 (2026-08-02)

### ✨ Features

* migrate from add-on packaging to app packaging
* switch image naming to a single multi-arch image (`ghcr.io/tigattack/app-smartctl-exporter`)
* remove `build.yaml` and move base image selection into `Dockerfile`

## 1.2.0 (2025-11-14)

### 🐛 Bug Fixes

* correctly parse `smartctl_devices`

### ♻️ Code Refactoring

* update launch scripts

## 1.1.0 (2025-11-13)

### ✨ Features

* set startup type to service (starts before HASS Core)

### ♻️ Code Refactoring

* refactor startup script to make better use of bashio

## 1.0.0 (2025-11-12)

### 🧹 Miscellaneous Chores

* rename the add-on directory in the repository
* update the add-on description

### 🛠️ Build System

* tweak the Dockerfile and build

## 0.2.1 (2025-11-10)

### 📝 Documentation

* update documentation

## 0.2.0 (2025-11-10)

### 🐛 Bug Fixes

* use `full_access` to allow smartctl to access all disks

## 0.1.0 (2025-11-10)

### ✨ Features

* initial release
