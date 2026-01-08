#!/usr/bin/env python3
"""
Basic usage example for AI Sandbox Orchestrator.

This example shows how to programmatically use the orchestrator
to create a sandbox session, make changes, validate, and promote.
"""

import asyncio
from pathlib import Path

from ward.core.config import SandboxConfig, AutonomyLevel, ValidationMode
from ward.core.orchestrator import Orchestrator


async def main():
    """Basic usage example."""
    
    # 1. Setup configuration
    config = SandboxConfig(
        main_codebase=Path("/path/to/your/project"),
        autonomy_level=AutonomyLevel.VALIDATED,
        validation_mode=ValidationMode.STRICT,
        max_files_per_session=10,
        max_lines_changed=500,
        session_timeout_minutes=30
    )
    
    # 2. Create orchestrator
    orchestrator = Orchestrator(config)
    
    # 3. Start a new session
    print("🚀 Starting new sandbox session...")
    session = await orchestrator.start_session(
        task_description="Fix authentication bug in login module",
        scope_paths=["src/auth/*.py", "tests/test_auth.py"]
    )
    
    print(f"✅ Session created: {session.id}")
    print(f"📁 Sandbox path: {session.sandbox_path}")
    
    # 4. Simulate file changes (normally done by AI)
    print("\n📝 Making changes in sandbox...")
    
    # Write a file
    result = await orchestrator.intercept_file_write(
        session.id,
        "src/auth/login.py",
        '''def authenticate_user(username, password):
    """Authenticate user with improved security."""
    if not username or not password:
        raise ValueError("Username and password are required")
    
    # Hash password properly
    import hashlib
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    
    # Check against database
    return check_user_credentials(username, password_hash)

def check_user_credentials(username, password_hash):
    """Check user credentials against database."""
    # Implementation here
    return True
'''
    )
    
    if result.allowed:
        print("✅ File written to sandbox")
    else:
        print(f"❌ File write blocked: {result.error}")
        return
    
    # 5. Run a command in sandbox
    print("\n🧪 Running tests in sandbox...")
    cmd_result = await orchestrator.intercept_command(
        session.id,
        "python -m pytest tests/test_auth.py -v"
    )
    
    if cmd_result.allowed:
        print("✅ Tests executed in sandbox")
        print(f"📊 Result: {cmd_result.result}")
    else:
        print(f"❌ Command blocked: {cmd_result.error}")
    
    # 6. Get session status
    print("\n📊 Session status:")
    feedback = orchestrator.get_session_feedback(session.id)
    print(f"Status: {feedback['status']}")
    print(f"Files changed: {feedback['changes_summary']['total_files']}")
    print(f"Lines added: {feedback['changes_summary']['total_lines_added']}")
    
    # 7. Validate changes
    print("\n🔍 Validating changes...")
    validation_results = await orchestrator.validate_session(session.id)
    
    all_passed = all(result.passed for result in validation_results)
    print(f"Validation results: {'✅ PASSED' if all_passed else '❌ FAILED'}")
    
    for result in validation_results:
        status = "✅" if result.passed else "❌"
        print(f"  {status} {result.validator_name}: {result.message}")
    
    # 8. Promote or rollback based on validation
    if all_passed:
        print("\n🚀 Promoting changes to main codebase...")
        success = await orchestrator.promote_session(session.id)
        if success:
            print("✅ Changes promoted successfully!")
        else:
            print("❌ Failed to promote changes")
    else:
        print("\n🔄 Rolling back changes...")
        await orchestrator.rollback_session(session.id)
        print("✅ Changes rolled back")
    
    # 9. Get final metrics
    print("\n📈 Final session metrics:")
    metrics = await orchestrator.get_session_metrics(session.id)
    print(f"Duration: {metrics['duration_minutes']:.1f} minutes")
    print(f"Validation success rate: {metrics['validations']['success_rate']:.1%}")
    print(f"Commands executed: {metrics['commands']['total']}")


if __name__ == "__main__":
    asyncio.run(main())