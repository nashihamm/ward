"""
Example usage of the AI Sandbox Orchestrator.

This script demonstrates how to use the orchestrator to safely manage
AI-generated code changes with validation gates and sandbox isolation.
"""

from __future__ import annotations

import asyncio
from pathlib import Path

from ward.core.config import (
    AutonomyLevel,
    SandboxConfig,
    ValidationMode,
)
from ward.core.orchestrator import Orchestrator


async def basic_usage():
    """
    Basic usage: Start a session, make changes, validate, and promote.
    """
    print("=== Basic Usage Example ===\n")

    # 1. Initialize configuration
    config = SandboxConfig(
        main_codebase=Path("/path/to/your/project"),  # Change this!
        validation_mode=ValidationMode.STRICT,
        autonomy_level=AutonomyLevel.VALIDATED,
        max_files_per_session=10,
        require_tests_pass=True,
    )

    # 2. Create orchestrator
    orchestrator = Orchestrator(config)

    # 3. Start a sandboxed session
    session = await orchestrator.start_session(
        task_description="Add user authentication feature",
        scope_paths=["src/auth/*.py", "tests/test_auth.py"],
    )
    print(f"Started session: {session.id}")
    print(f"Sandbox path: {session.sandbox_path}\n")

    # 4. Intercept file write (AI makes a change)
    result = await orchestrator.intercept_file_write(
        session.id,
        "src/auth/login.py",
        '''"""User login functionality."""

def authenticate_user(username: str, password: str) -> bool:
    """Authenticate a user with username and password."""
    # TODO: Implement actual authentication
    return username == "admin" and password == "secret"
''',
    )

    if result.allowed:
        print(f"✓ File written to sandbox: src/auth/login.py")
        print(f"  Feedback: {result.feedback}\n")
    else:
        print(f"✗ Write blocked: {result.error}\n")
        return

    # 5. Run a command in the sandbox
    cmd_result = await orchestrator.intercept_command(
        session.id,
        "python -m pytest tests/",
    )

    if cmd_result.allowed:
        print(f"✓ Command executed: python -m pytest")
        print(f"  Output: {cmd_result.result.get('stdout', '')[:200]}...\n")

    # 6. Validate all changes
    print("Running validation gates...")
    validation_results = await orchestrator.validate_session(session.id)

    for vr in validation_results:
        status = "✓" if vr.passed else "✗"
        print(f"  {status} {vr.validator_name}: {vr.message}")

        if vr.errors:
            for error in vr.errors:
                print(f"    ERROR: {error}")
        if vr.warnings:
            for warning in vr.warnings:
                print(f"    WARN: {warning}")

    print()

    # 7. Check if we can promote
    all_passed = all(vr.passed for vr in validation_results)
    if all_passed:
        print("✓ All validations passed!")

        # 8. Get diff summary
        feedback = orchestrator.get_session_feedback(session.id)
        print(f"\nChanges summary:")
        print(f"  Files changed: {feedback['diff_summary']['total_files']}")
        print(f"  Lines added: {feedback['diff_summary']['total_lines_added']}")
        print(f"  Lines removed: {feedback['diff_summary']['total_lines_removed']}")

        # 9. Promote changes to main codebase
        print("\nPromoting changes to main codebase...")
        success = await orchestrator.promote_session(session.id)

        if success:
            print("✓ Changes successfully promoted!\n")
        else:
            print("✗ Promotion failed\n")
    else:
        print("✗ Validation failed - not promoting\n")

        # Rollback if validation fails
        print("Rolling back changes...")
        await orchestrator.rollback_session(session.id)
        print("✓ Changes rolled back\n")


async def copilot_to_autopilot_demo():
    """
    Demonstration of transitioning from Copilot to Autopilot mode.

    Shows different autonomy levels and how they affect workflow.
    """
    print("\n=== Copilot to Autopilot Transition Demo ===\n")

    project_path = Path("/path/to/your/project")  # Change this!

    # Level 1: Supervised (Copilot mode - full human oversight)
    print("1. SUPERVISED MODE (Copilot)")
    print("   - Every action requires approval")
    print("   - AI suggests, human decides\n")

    copilot_config = SandboxConfig(
        main_codebase=project_path,
        autonomy_level=AutonomyLevel.SUPERVISED,
        validation_mode=ValidationMode.STRICT,
    )

    # Level 2: Validated (Hybrid - AI can proceed if tests pass)
    print("2. VALIDATED MODE (Hybrid)")
    print("   - AI can auto-promote if all validations pass")
    print("   - Tests must pass, no syntax errors")
    print("   - Human reviews only on failures\n")

    validated_config = SandboxConfig(
        main_codebase=project_path,
        autonomy_level=AutonomyLevel.VALIDATED,
        validation_mode=ValidationMode.STRICT,
        require_tests_pass=True,
    )

    # Level 3: Autonomous (Autopilot - full autonomy with audit)
    print("3. AUTONOMOUS MODE (Autopilot)")
    print("   - AI works independently")
    print("   - All actions logged for audit")
    print("   - Only critical issues require human intervention\n")

    autopilot_config = SandboxConfig(
        main_codebase=project_path,
        autonomy_level=AutonomyLevel.AUTONOMOUS,
        validation_mode=ValidationMode.AUDIT_ONLY,  # Log but don't block
        max_files_per_session=50,
        blocked_paths=[".env", "config/secrets.py"],  # Still protect critical files
    )

    print("Recommendation for 2026-2027:")
    print("  Start with VALIDATED mode (hybrid)")
    print("  Gradually increase to AUTONOMOUS as confidence grows")
    print("  Keep critical paths protected with blocked_paths\n")


async def custom_validator_example():
    """
    Example of adding custom validators for specific requirements.
    """
    print("\n=== Custom Validator Example ===\n")

    from ward.core.session import Session, ValidationResult

    # Define a custom validator
    async def no_print_statements(session: Session) -> ValidationResult:
        """Custom validator: ensure no print() statements in production code."""
        errors = []

        for fc in session.file_changes:
            if fc.operation == "delete":
                continue
            if not str(fc.path).endswith(".py"):
                continue
            if "test" in str(fc.path).lower():
                continue  # Allow prints in tests

            if fc.new_content and "print(" in fc.new_content:
                line_num = fc.new_content[: fc.new_content.find("print(")].count("\n") + 1
                errors.append(f"{fc.path}:{line_num}: print() statement found")

        return ValidationResult(
            validator_name="no_print_statements",
            passed=len(errors) == 0,
            message="No print statements" if len(errors) == 0 else "Print statements found",
            errors=errors,
        )

    # Use the custom validator
    config = SandboxConfig(
        main_codebase=Path("/path/to/your/project"),
        validation_mode=ValidationMode.STRICT,
    )

    orchestrator = Orchestrator(config)
    orchestrator.add_validator(no_print_statements)

    print("✓ Custom validator registered: no_print_statements")
    print("  This validator will reject any code with print() statements\n")


async def mcp_server_integration():
    """
    Example of how the MCP server integrates with Claude Desktop.
    """
    print("\n=== MCP Server Integration ===\n")

    print("To use with Claude Desktop, add to claude_desktop_config.json:")
    print(
        """
{
  "mcpServers": {
    "ward": {
      "command": "python",
      "args": ["-m", "ward.mcp_servers.sandbox_server"],
      "env": {
        "SANDBOX_MAIN_CODEBASE": "/path/to/your/project",
        "SANDBOX_VALIDATION_MODE": "strict",
        "SANDBOX_AUTONOMY_LEVEL": "validated"
      }
    }
  }
}
"""
    )

    print("\nOnce configured, Claude will have access to these tools:")
    print("  1. sandbox_start_session - Start a new sandboxed work session")
    print("  2. sandbox_write_file - Write files safely in sandbox")
    print("  3. sandbox_read_file - Read from sandbox or main codebase")
    print("  4. sandbox_delete_file - Mark files for deletion")
    print("  5. sandbox_run_command - Execute commands in sandbox")
    print("  6. sandbox_get_status - Get current session status")
    print("  7. sandbox_validate - Run all validation gates")
    print("  8. sandbox_promote - Promote validated changes to main")
    print("  9. sandbox_rollback - Discard all changes")
    print("  10. sandbox_diff - View changes before promotion\n")

    print("Workflow with Claude:")
    print("  1. Claude calls sandbox_start_session")
    print("  2. Claude makes changes using sandbox_write_file")
    print("  3. Claude runs sandbox_validate to check changes")
    print("  4. If validation passes, Claude calls sandbox_promote")
    print("  5. Changes are safely applied to your codebase!\n")


async def main():
    """Run all examples."""
    print("=" * 60)
    print("AI Sandbox Orchestrator - Usage Examples")
    print("=" * 60)
    print()

    # Note: These examples require a valid project path
    # Uncomment and modify paths to run

    # await basic_usage()
    # await copilot_to_autopilot_demo()
    # await custom_validator_example()
    await mcp_server_integration()

    print("\n" + "=" * 60)
    print("For more examples, see: https://github.com/nashihamm/ward")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
