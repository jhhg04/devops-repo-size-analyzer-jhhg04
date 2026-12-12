import os
import time
from pathlib import Path

from config import IGNORED_FOLDERS
from models import FileInfo, RepositoryStats

def should_ignore(directory: Path) -> bool:
    """Check whether a directory should be ignored."""
    return directory.name in IGNORED_FOLDERS

def scan_repository(repo_path: Path) -> RepositoryStats:
    """Scan repository and collect file and directory statistics."""

    repo_path = repo_path.resolve()

    if not repo_path.exists():
        raise FileNotFoundError(
            f"Repository path does not exist: {repo_path}"
        )

    if not repo_path.is_dir():
        raise NotADirectoryError(
            f"Repository path is not a directory: {repo_path}"
        )

    start_time = time.perf_counter()

    files: list[FileInfo] = []
    folder_sizes: dict[Path, int] = {}
    total_size = 0

    for current_dir, dir_names, file_names in os.walk(
        repo_path,
        followlinks=False,
    ):
        current_path = Path(current_dir)

        # Exclude ignored directories before traversal.
        dir_names[:] = [
            name
            for name in dir_names
            if not should_ignore(current_path / name)
        ]    

    for file_name in file_names:
        file_path = current_path / file_name

        try:
            if file_path.is_symlink() or not
            file_path.is_file():
                continue

            file_size = file_path.stat().st_size

        except OSError:    
            continue

        files.append(
            FileInfo(
                path=file_path,
                size=file_size,
            )
        )

        total_size += file_size

        # Accumulate size in parent directories.
        parent = file_path.parent

        while parent != repo_path.parent: 
            folder_sizes[parent] = (
                folder_sizes.get(parent, 0) + file_size
            )

            if parent == repo_path:
                break

            parent = parent.parent

    elapsed_seconds = time.perf_counter() - start_time

    return RepositoryStats(
        total_files=len(files),
        folder_sizes=folder_sizes,
        total_size=total_size,
        file_count=file_count,
        elapsed_seconds=elapsed,
    )    