from .formatter import format_size
from .models import RepositoryStats

def print_summary(stats: RepositoryStats) -> None:
    """Print general repository statistics."""

    average_size = (
        stats.total_size / stats.file_count
        if stats.file_count
        else 0
    )

    print("=" * 100)
    print("SUMMARY")
    print("=" * 100)

    print(f"Files analyzed      : {stats.total_files:,}")
    print(f"Total size          : {format_size(stats.total_size)}")
    print(f"Average file size   : {format_size(int(average_size))}")

    
    print(f"Directories analyzed: {len(stats.folder_sizes):,}")
    print(f"Repository size     : {format_size(stats.total_size)}")
    print(f"Average file size   : {format_size(int(average_size))}")
    print(f"Elapsed time        : {stats.elapsed_seconds:.2f} seconds")

def print_largest_files(
    stats: RepositoryStats,
    limit: int,
) -> None:        

    largest_files = sorted(
        stats.files,
        key=lambda file: file.size,
        reverse=True,
    )

    print()
    print("=" * 100)
    print(f"TOP {limit} LARGEST FILES")
    print("=" * 100)

    for file_info in largest_files[:limit]:
        print(
            f"{format_size(file_info.size):>12}  "   
            f"{file_info.path}"
        )

def print_largest_folders(
    stats: RepositoryStats,
    limit: int,
)-> None:   

    largest_folders = sorted(
        stats.folder_sizes.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    print()
    print("=" * 100)
    print(f"TOP {limit} LARGEST DIRECTORIES")
    print("=" * 100)

    for folder_path, folder_size in largest_folders[:limit]:
        print(
            f"{format_size(folder_size):>12}  "
            f"{folder_path}"
        )
