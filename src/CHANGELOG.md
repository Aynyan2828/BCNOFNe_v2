# CHANGELOG - BCNOFNe

## [2.0.0] - 2024-03-04
### Added
- **Docker-Native Architecture**: Fully containerized environment using Docker Compose.
- **Centralized Path Management**: `src/config/paths.py` now controls all system-wide paths via environment variables.
- **Unified Dependency Management**: Consolidated service-specific requirements into a single `requirements.txt`.
- **System-wide Versioning**: Added `VERSION` file and `version.py` module for SemVer management.
- **Enhanced Health Monitoring**: `health_monitor.py` now performs write availability checks instead of hardcoded mount point verification.
- **GUI Path Detection**: `gui_app.py` now dynamically detects SSD/HDD paths from centralized configuration.

### Changed
- Refactored `main.py`, `line_bot.py`, `oled_fan_controller.py`, `system_status.py`, and `generate_cache.py` to eliminate hardcoded host paths (e.g., `/home/pi`, `/tmp`).
- Standardized data persistence tree under `/data` (container-side).
- Optimized logging structure for container stdout redirection and persistent log rotation.

### Fixed
- Resolved multiple linting errors in `line_bot.py` related to type inference and redundant imports.
- Corrected hardcoded mount point checks in `health_monitor.py` and `gui_app.py`.
- Improved IPC file locations for better coordination between container services.
