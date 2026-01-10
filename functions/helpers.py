import os


def check_directory(working_directory, directory):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath(
        [working_dir_abs, target_dir]) == working_dir_abs

    return valid_target_dir, target_dir


def check_file(working_directory, file_path):
    file_path_list = file_path.split("/")
    file_name = file_path_list[-1]
    file_dir_path = "/".join(file_path_list[:-1])
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_dir_path))
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

    valid_target_dir = os.path.commonpath(
        [working_dir_abs, target_dir]) == working_dir_abs

    valid_target_file = os.path.commonpath(
        [working_dir_abs, target_dir]) == working_dir_abs

    valid_target = valid_target_dir and valid_target_file
    return valid_target, target_dir, target_file, file_name
