from timber.parser import count_log_levels
import tempfile
import os

def test_count_log_levels_basic():
    """Test counting log levels in a basic log file."""
    
    fd, temp_path = tempfile.mkstemp(suffix='.log', text=True)
    os.close(fd)

    try:
        with open(temp_path, 'w') as f:
            f.write("2025-01-26 10:00:00 INFO Application started\n")
            f.write("2025-01-26 10:00:01 ERROR Database connection failed\n")
            f.write("2025-01-26 10:00:02 WARN Low memory\n")
            f.write("2025-01-26 10:00:03 INFO Processing request\n")
            f.write("2025-01-26 10:00:04 ERROR Timeout\n")

        counts = count_log_levels(temp_path)

        assert counts['INFO'] == 2
        assert counts['WARN'] == 1
        assert counts['ERROR'] == 2

    finally:
        os.unlink(temp_path)



def test_count_log_levels_file_not_found():
    """Test that a non-existent file returns None."""
    counts = count_log_levels("/this/file/does/not/exist.log")
    assert counts is None

def test_count_log_levels_file_empty():
    """Test that an empty file returns correct count."""
    fd, temp_path = tempfile.mkstemp(suffix='.log', text=True)
    os.close(fd)

    try:
        counts = count_log_levels(temp_path)

        assert counts['INFO'] == 0
        assert counts['WARN'] == 0
        assert counts['ERROR'] == 0
        
    finally:
        os.unlink(temp_path)


def test_count_log_levels_case_insensitive():
    """Test that log levels are matched case-insensitively."""
    
    fd, temp_path = tempfile.mkstemp(suffix='.log', text=True)
    os.close(fd)

    try:
        with open(temp_path, 'w') as f:
            f.write("2025-01-26 10:00:00 info Lowercase info\n")
            f.write("2025-01-26 10:00:01 Error Mixed case error\n")
            f.write("2025-01-26 10:00:02 WARN Uppercase warn\n")
            f.write("2025-01-26 10:00:02 error Lowercase error\n")

        counts = count_log_levels(temp_path)

        assert counts['INFO'] == 1
        assert counts['ERROR'] == 2
        assert counts['WARN'] == 1

    finally:
        os.unlink(temp_path)


