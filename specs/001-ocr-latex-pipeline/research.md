# Research: OCR-to-LaTeX Pipeline

**Date**: 2026-02-02
**Phase**: 0
**Input**: Technical Context unknowns from [plan.md](plan.md)

## Research Tasks & Findings

### Python Version Requirements

**Decision**: Python 3.8+  
**Rationale**: Requires subprocess.run with text=True and capture_output for clean output handling. 3.8+ provides better pathlib integration and typing support.  
**Alternatives Considered**: 
- 3.7: Lacks some subprocess features, more verbose code
- 3.9+: Additional features not needed for this scope

### External Binary Execution Best Practices

**Decision**: Use subprocess.run with check=True, capture stdout/stderr, validate executables with shutil.which  
**Rationale**: Ensures reliable execution, proper error propagation, cross-platform compatibility.  
**Alternatives Considered**:
- os.system: Insecure, no output capture
- Popen: More complex, error-prone

### Cross-Platform Path Detection

**Decision**: platform.system() for OS detection, shutil.which for executable location, config file for user overrides  
**Rationale**: Handles Windows/Linux/macOS differences automatically, allows user customization.  
**Alternatives Considered**:
- Hard-coded paths: Violates constitution
- Environment variables only: Less flexible

### Error Handling for Missing Dependencies

**Decision**: Pre-check executables on startup, raise informative exceptions with installation instructions  
**Rationale**: Fail fast with clear guidance, prevents partial execution.  
**Alternatives Considered**:
- Runtime checks: Slower, confusing errors
- Silent failures: Poor user experience

### Logging Configuration

**Decision**: Python logging module with configurable levels, file + console output  
**Rationale**: Standard library, flexible, supports debugging needs.  
**Alternatives Considered**:
- Print statements: Not configurable, hard to filter
- External loggers: Unnecessary complexity

### Configuration File Format

**Decision**: YAML with pyyaml library  
**Rationale**: Human-readable, supports comments, good for hierarchical config.  
**Alternatives Considered**:
- JSON: Less readable for users
- INI: Limited structure
- TOML: Good alternative, but YAML more common for configs