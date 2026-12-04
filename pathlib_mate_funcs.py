"""مولّد تلقائياً — مكتبة pathlib_mate لـ APL.

مكتبة pathlib_mate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathlib_mate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHLIB_MATE_FUNCS = {
    "باثليب_مات_باثليب_2_بور_بوسيكس_مسار": "pathlib_mate.pathlib2.PurePosixPath",
    "باثليب_مات_باثليب_2_بور_مسار": "pathlib_mate.pathlib2.PurePath",
    "باثليب_مات_باثليب_2_بور_مسار_اس_بوسيكس": "pathlib_mate.pathlib2.PurePath.as_posix",
    "باثليب_مات_باثليب_2_بور_مسار_اس_وري": "pathlib_mate.pathlib2.PurePath.as_uri",
    "باثليب_مات_باثليب_2_بور_مسار_جوينباث": "pathlib_mate.pathlib2.PurePath.joinpath",
    "باثليب_مات_باثليب_2_بور_مسار_ريلاتيف_إلى": "pathlib_mate.pathlib2.PurePath.relative_to",
    "باثليب_مات_باثليب_2_بور_مسار_طابق": "pathlib_mate.pathlib2.PurePath.match",
    "باثليب_مات_باثليب_2_بور_مسار_هل_ابسولوت": "pathlib_mate.pathlib2.PurePath.is_absolute",
    "باثليب_مات_باثليب_2_بور_مسار_هل_ريسيرفيد": "pathlib_mate.pathlib2.PurePath.is_reserved",
    "باثليب_مات_باثليب_2_بور_مسار_ويث_اسم": "pathlib_mate.pathlib2.PurePath.with_name",
    "باثليب_مات_باثليب_2_بور_مسار_ويث_سوفيكس": "pathlib_mate.pathlib2.PurePath.with_suffix",
    "باثليب_مات_باثليب_2_بور_نوافذ_مسار": "pathlib_mate.pathlib2.PureWindowsPath",
    "باثليب_مات_باثليب_2_بوسيكس_مسار": "pathlib_mate.pathlib2.PosixPath",
    "باثليب_مات_باثليب_2_مسار": "pathlib_mate.pathlib2.Path",
    "باثليب_مات_باثليب_2_مسار_ابسولوت": "pathlib_mate.pathlib2.Path.absolute",
    "باثليب_مات_باثليب_2_مسار_افتح": "pathlib_mate.pathlib2.Path.open",
    "باثليب_مات_باثليب_2_مسار_اقرأ_بايتات": "pathlib_mate.pathlib2.Path.read_bytes",
    "باثليب_مات_باثليب_2_مسار_اقرأ_نص": "pathlib_mate.pathlib2.Path.read_text",
    "باثليب_مات_باثليب_2_مسار_اكتب_بايتات": "pathlib_mate.pathlib2.Path.write_bytes",
    "باثليب_مات_باثليب_2_مسار_اكتب_نص": "pathlib_mate.pathlib2.Path.write_text",
    "باثليب_مات_باثليب_2_مسار_تاوتش": "pathlib_mate.pathlib2.Path.touch",
    "باثليب_مات_باثليب_2_مسار_تشمود": "pathlib_mate.pathlib2.Path.chmod",
    "باثليب_مات_باثليب_2_مسار_جلوب": "pathlib_mate.pathlib2.Path.glob",
    "باثليب_مات_باثليب_2_مسار_جمّع": "pathlib_mate.pathlib2.Path.group",
    "باثليب_مات_باثليب_2_مسار_حالة": "pathlib_mate.pathlib2.Path.stat",
    "باثليب_مات_باثليب_2_مسار_رجلوب": "pathlib_mate.pathlib2.Path.rglob",
    "باثليب_مات_باثليب_2_مسار_رمدير": "pathlib_mate.pathlib2.Path.rmdir",
    "باثليب_مات_باثليب_2_مسار_ريبلاك": "pathlib_mate.pathlib2.Path.replace",
    "باثليب_مات_باثليب_2_مسار_ريسولف": "pathlib_mate.pathlib2.Path.resolve",
    "باثليب_مات_باثليب_2_مسار_رينام": "pathlib_mate.pathlib2.Path.rename",
    "باثليب_مات_باثليب_2_مسار_ساميفيل": "pathlib_mate.pathlib2.Path.samefile",
    "باثليب_مات_باثليب_2_مسار_سيملينك_إلى": "pathlib_mate.pathlib2.Path.symlink_to",
    "باثليب_مات_باثليب_2_مسار_كود": "pathlib_mate.pathlib2.Path.cwd",
    "باثليب_مات_باثليب_2_مسار_لتشمود": "pathlib_mate.pathlib2.Path.lchmod",
    "باثليب_مات_باثليب_2_مسار_لستات": "pathlib_mate.pathlib2.Path.lstat",
    "باثليب_مات_باثليب_2_مسار_مكدير": "pathlib_mate.pathlib2.Path.mkdir",
    "باثليب_مات_باثليب_2_مسار_هل_الأول_دخولاً": "pathlib_mate.pathlib2.Path.is_fifo",
    "باثليب_مات_باثليب_2_مسار_هل_بلوك_ديفيك": "pathlib_mate.pathlib2.Path.is_block_device",
    "باثليب_مات_باثليب_2_مسار_هل_حرف_ديفيك": "pathlib_mate.pathlib2.Path.is_char_device",
    "باثليب_مات_باثليب_2_مسار_هل_دير": "pathlib_mate.pathlib2.Path.is_dir",
    "باثليب_مات_باثليب_2_مسار_هل_سوكيت": "pathlib_mate.pathlib2.Path.is_socket",
    "باثليب_مات_باثليب_2_مسار_هل_سيملينك": "pathlib_mate.pathlib2.Path.is_symlink",
    "باثليب_مات_باثليب_2_مسار_هل_ماونت": "pathlib_mate.pathlib2.Path.is_mount",
    "باثليب_مات_باثليب_2_مسار_هل_ملف": "pathlib_mate.pathlib2.Path.is_file",
    "باثليب_مات_باثليب_2_مسار_هوم": "pathlib_mate.pathlib2.Path.home",
    "باثليب_مات_باثليب_2_مسار_ونلينك": "pathlib_mate.pathlib2.Path.unlink",
    "باثليب_مات_باثليب_2_مسار_ونير": "pathlib_mate.pathlib2.Path.owner",
    "باثليب_مات_باثليب_2_مسار_يتيردير": "pathlib_mate.pathlib2.Path.iterdir",
    "باثليب_مات_باثليب_2_مسار_يكسباندوسير": "pathlib_mate.pathlib2.Path.expanduser",
    "باثليب_مات_باثليب_2_مسار_يكسيستس": "pathlib_mate.pathlib2.Path.exists",
    "باثليب_مات_باثليب_2_نوافذ_مسار": "pathlib_mate.pathlib2.WindowsPath",
    "باثليب_مات_باثليب_2_نوافذ_مسار_جمّع": "pathlib_mate.pathlib2.WindowsPath.group",
    "باثليب_مات_باثليب_2_نوافذ_مسار_هل_ماونت": "pathlib_mate.pathlib2.WindowsPath.is_mount",
    "باثليب_مات_باثليب_2_نوافذ_مسار_ونير": "pathlib_mate.pathlib2.WindowsPath.owner",
    "باثليب_مات_فيندور_بيتيست_كوف_هيلبير_تيمب_كود": "pathlib_mate.vendor.pytest_cov_helper.temp_cwd",
    "باثليب_مات_فيندور_بيتيست_كوف_هيلبير_شغّل_كوف_تيست": "pathlib_mate.vendor.pytest_cov_helper.run_cov_test",
    "باثليب_مات_فيندور_سيكس_أضف_موف": "pathlib_mate.vendor.six.add_move",
    "باثليب_مات_فيندور_سيكس_أضف_ميتاكلاس": "pathlib_mate.vendor.six.add_metaclass",
    "باثليب_مات_فيندور_سيكس_إنشاء_ونباوند_ميثود": "pathlib_mate.vendor.six.create_unbound_method",
    "باثليب_مات_فيندور_سيكس_احذف_موف": "pathlib_mate.vendor.six.remove_move",
    "باثليب_مات_فيندور_سيكس_اسيرت_ريجيكس": "pathlib_mate.vendor.six.assertRegex",
    "باثليب_مات_فيندور_سيكس_اسيرت_ريسيس_ريجيكس": "pathlib_mate.vendor.six.assertRaisesRegex",
    "باثليب_مات_فيندور_سيكس_اسيرت_عدد_يكوال": "pathlib_mate.vendor.six.assertCountEqual",
    "باثليب_مات_فيندور_سيكس_اسيرت_نوت_ريجيكس": "pathlib_mate.vendor.six.assertNotRegex",
    "باثليب_مات_فيندور_سيكس_ب": "pathlib_mate.vendor.six.b",
    "باثليب_مات_فيندور_سيكس_بيثون_2_ونيكود_كومباتيبل": "pathlib_mate.vendor.six.python_2_unicode_compatible",
    "باثليب_مات_فيندور_سيكس_جلب_ونباوند_فونكتيون": "pathlib_mate.vendor.six.get_unbound_function",
    "باثليب_مات_فيندور_سيكس_ريريس": "pathlib_mate.vendor.six.reraise",
    "باثليب_مات_فيندور_سيكس_ريس_فروم": "pathlib_mate.vendor.six.raise_from",
    "باثليب_مات_فيندور_سيكس_مودول_سيكس_موفيس_ورليب": "pathlib_mate.vendor.six.Module_six_moves_urllib",
    "باثليب_مات_فيندور_سيكس_مودول_سيكس_موفيس_ورليب_بارس": "pathlib_mate.vendor.six.Module_six_moves_urllib_parse",
    "باثليب_مات_فيندور_سيكس_مودول_سيكس_موفيس_ورليب_خطأ": "pathlib_mate.vendor.six.Module_six_moves_urllib_error",
    "باثليب_مات_فيندور_سيكس_مودول_سيكس_موفيس_ورليب_روبوتبارسير": "pathlib_mate.vendor.six.Module_six_moves_urllib_robotparser",
    "باثليب_مات_فيندور_سيكس_مودول_سيكس_موفيس_ورليب_ريسبونس": "pathlib_mate.vendor.six.Module_six_moves_urllib_response",
    "باثليب_مات_فيندور_سيكس_مودول_سيكس_موفيس_ورليب_ريكويست": "pathlib_mate.vendor.six.Module_six_moves_urllib_request",
    "باثليب_مات_فيندور_سيكس_موفيد_اتريبوت": "pathlib_mate.vendor.six.MovedAttribute",
    "باثليب_مات_فيندور_سيكس_موفيد_مودول": "pathlib_mate.vendor.six.MovedModule",
    "باثليب_مات_فيندور_سيكس_و": "pathlib_mate.vendor.six.u",
    "باثليب_مات_فيندور_سيكس_ويث_ميتاكلاس": "pathlib_mate.vendor.six.with_metaclass",
    "باثليب_مات_فيندور_سيكس_يتيرفالويس": "pathlib_mate.vendor.six.itervalues",
    "باثليب_مات_فيندور_سيكس_يتيركيس": "pathlib_mate.vendor.six.iterkeys",
    "باثليب_مات_فيندور_سيكس_يتيرليستس": "pathlib_mate.vendor.six.iterlists",
    "باثليب_مات_فيندور_سيكس_يتيريتيمس": "pathlib_mate.vendor.six.iteritems",
    "باثليب_مات_فيندور_سيكس_ينسور_بيناري": "pathlib_mate.vendor.six.ensure_binary",
    "باثليب_مات_فيندور_سيكس_ينسور_نص": "pathlib_mate.vendor.six.ensure_str",
    "باثليب_مات_فيندور_سيكس_ينسور_نص_2": "pathlib_mate.vendor.six.ensure_text",
    "باثليب_مات_فيندور_فيليوتيلس_اتوميك_رينام": "pathlib_mate.vendor.fileutils.atomic_rename",
    "باثليب_مات_فيندور_فيليوتيلس_اتوميك_ساف": "pathlib_mate.vendor.fileutils.atomic_save",
    "باثليب_مات_فيندور_فيليوتيلس_اتوميك_سافير": "pathlib_mate.vendor.fileutils.AtomicSaver",
    "باثليب_مات_فيندور_فيليوتيلس_اتوميك_سافير_سيتوب": "pathlib_mate.vendor.fileutils.AtomicSaver.setup",
    "باثليب_مات_فيندور_فيليوتيلس_انسخ_تري": "pathlib_mate.vendor.fileutils.copy_tree",
    "باثليب_مات_فيندور_فيليوتيلس_تكرار_جد_فيليس": "pathlib_mate.vendor.fileutils.iter_find_files",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف": "pathlib_mate.vendor.fileutils.DummyFile",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_أغلق": "pathlib_mate.vendor.fileutils.DummyFile.close",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_ابحث": "pathlib_mate.vendor.fileutils.DummyFile.seek",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_اقرأ": "pathlib_mate.vendor.fileutils.DummyFile.read",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_اكتب": "pathlib_mate.vendor.fileutils.DummyFile.write",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_التالي": "pathlib_mate.vendor.fileutils.DummyFile.next",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_ترونكات": "pathlib_mate.vendor.fileutils.DummyFile.truncate",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_تيل": "pathlib_mate.vendor.fileutils.DummyFile.tell",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_ريدلين": "pathlib_mate.vendor.fileutils.DummyFile.readline",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_ريدلينيس": "pathlib_mate.vendor.fileutils.DummyFile.readlines",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_فلوش": "pathlib_mate.vendor.fileutils.DummyFile.flush",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_فيلينو": "pathlib_mate.vendor.fileutils.DummyFile.fileno",
    "باثليب_مات_فيندور_فيليوتيلس_دومي_ملف_وريتيلينيس": "pathlib_mate.vendor.fileutils.DummyFile.writelines",
    "باثليب_مات_فيندور_فيليوتيلس_ريبلاك": "pathlib_mate.vendor.fileutils.replace",
    "باثليب_مات_فيندور_فيليوتيلس_ضبط_كلويكسيك": "pathlib_mate.vendor.fileutils.set_cloexec",
    "باثليب_مات_فيندور_فيليوتيلس_مسار_إلى_ونيكود": "pathlib_mate.vendor.fileutils.path_to_unicode",
    "باثليب_مات_فيندور_فيليوتيلس_مكدير_ب": "pathlib_mate.vendor.fileutils.mkdir_p",
    "باثليب_مات_فيندور_فيليوتيلس_ملف_بيرمس": "pathlib_mate.vendor.fileutils.FilePerms",
    "باثليب_مات_فيندور_فيليوتيلس_ملف_بيرمس_فروم_صحيح": "pathlib_mate.vendor.fileutils.FilePerms.from_int",
    "باثليب_مات_فيندور_فيليوتيلس_ملف_بيرمس_فروم_مسار": "pathlib_mate.vendor.fileutils.FilePerms.from_path",
    "باثليب_مات_مات_اتر_اكسيسور_اتر_اكسيسور": "pathlib_mate.mate_attr_accessor.AttrAccessor",
    "باثليب_مات_مات_تول_بوكس_اضمم_تول_بوكس_اضمم": "pathlib_mate.mate_tool_box_zip.ToolBoxZip",
    "باثليب_مات_مات_تول_بوكس_اضمم_تول_بوكس_اضمم_باكوب": "pathlib_mate.mate_tool_box_zip.ToolBoxZip.backup",
    "باثليب_مات_مات_تول_بوكس_اضمم_تول_بوكس_اضمم_ماك_اضمم_ارتشيف": "pathlib_mate.mate_tool_box_zip.ToolBoxZip.make_zip_archive",
    "باثليب_مات_مات_تول_بوكس_اضمم_راند_نص": "pathlib_mate.mate_tool_box_zip.rand_str",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس": "pathlib_mate.mate_tool_box.ToolBox",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_اتوميك_افتح": "pathlib_mate.mate_tool_box.ToolBox.atomic_open",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_اتوميك_اكتب_بايتات": "pathlib_mate.mate_tool_box.ToolBox.atomic_write_bytes",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_اتوميك_اكتب_نص": "pathlib_mate.mate_tool_box.ToolBox.atomic_write_text",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_اوتو_كومبليت_تشويسيس": "pathlib_mate.mate_tool_box.ToolBox.auto_complete_choices",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_اوتوبيب_8": "pathlib_mate.mate_tool_box.ToolBox.autopep8",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_برينت_بيج_دير": "pathlib_mate.mate_tool_box.ToolBox.print_big_dir",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_برينت_بيج_دير_اند_بيج_ملف": "pathlib_mate.mate_tool_box.ToolBox.print_big_dir_and_big_file",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_برينت_بيج_ملف": "pathlib_mate.mate_tool_box.ToolBox.print_big_file",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_تريل_سباك": "pathlib_mate.mate_tool_box.ToolBox.trail_space",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_تيمب_كود": "pathlib_mate.mate_tool_box.ToolBox.temp_cwd",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_جلب_دير_فينجيربرينت": "pathlib_mate.mate_tool_box.ToolBox.get_dir_fingerprint",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_ملف_حالة": "pathlib_mate.mate_tool_box.ToolBox.file_stat",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_ملف_حالة_فور_كل": "pathlib_mate.mate_tool_box.ToolBox.file_stat_for_all",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_ميرور_إلى": "pathlib_mate.mate_tool_box.ToolBox.mirror_to",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_هل_يمبتي": "pathlib_mate.mate_tool_box.ToolBox.is_empty",
    "باثليب_مات_مات_تول_بوكس_تول_بوكس_يكسيكوت_بيفيل": "pathlib_mate.mate_tool_box.ToolBox.execute_pyfile",
    "باثليب_مات_مات_مسار_فيلتيرس_كل_صحيح": "pathlib_mate.mate_path_filters.all_true",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس": "pathlib_mate.mate_path_filters.PathFilters",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_اسيرت_هل_دير_اند_يكسيستس": "pathlib_mate.mate_path_filters.PathFilters.assert_is_dir_and_exists",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_اسيرت_هل_ملف_اند_يكسيستس": "pathlib_mate.mate_path_filters.PathFilters.assert_is_file_and_exists",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_اسيرت_يكسيستس": "pathlib_mate.mate_path_filters.PathFilters.assert_exists",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_رتّب_حسب_ابسباث": "pathlib_mate.mate_path_filters.PathFilters.sort_by_abspath",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_رتّب_حسب_اتيم": "pathlib_mate.mate_path_filters.PathFilters.sort_by_atime",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_رتّب_حسب_حجم": "pathlib_mate.mate_path_filters.PathFilters.sort_by_size",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_رتّب_حسب_فنام": "pathlib_mate.mate_path_filters.PathFilters.sort_by_fname",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_رتّب_حسب_كتيم": "pathlib_mate.mate_path_filters.PathFilters.sort_by_ctime",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_رتّب_حسب_متيم": "pathlib_mate.mate_path_filters.PathFilters.sort_by_mtime",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_رتّب_حسب_مد_5": "pathlib_mate.mate_path_filters.PathFilters.sort_by_md5",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_رتّب_حسب_يكست": "pathlib_mate.mate_path_filters.PathFilters.sort_by_ext",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت": "pathlib_mate.mate_path_filters.PathFilters.select",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_ارتشيف": "pathlib_mate.mate_path_filters.PathFilters.select_archive",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_اوديو": "pathlib_mate.mate_path_filters.PathFilters.select_audio",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_حسب_اتيم": "pathlib_mate.mate_path_filters.PathFilters.select_by_atime",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_حسب_باتيرن_ين_ابسباث": "pathlib_mate.mate_path_filters.PathFilters.select_by_pattern_in_abspath",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_حسب_باتيرن_ين_فنام": "pathlib_mate.mate_path_filters.PathFilters.select_by_pattern_in_fname",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_حسب_حجم": "pathlib_mate.mate_path_filters.PathFilters.select_by_size",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_حسب_كتيم": "pathlib_mate.mate_path_filters.PathFilters.select_by_ctime",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_حسب_متيم": "pathlib_mate.mate_path_filters.PathFilters.select_by_mtime",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_حسب_يكست": "pathlib_mate.mate_path_filters.PathFilters.select_by_ext",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_دير": "pathlib_mate.mate_path_filters.PathFilters.select_dir",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_فيديو": "pathlib_mate.mate_path_filters.PathFilters.select_video",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_كلمة": "pathlib_mate.mate_path_filters.PathFilters.select_word",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_ملف": "pathlib_mate.mate_path_filters.PathFilters.select_file",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_يكسيل": "pathlib_mate.mate_path_filters.PathFilters.select_excel",
    "باثليب_مات_مات_مسار_فيلتيرس_مسار_فيلتيرس_سيليكت_يماج": "pathlib_mate.mate_path_filters.PathFilters.select_image",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس": "pathlib_mate.mate_mutate_methods.MutateMethods",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_أسقط_أجزاء": "pathlib_mate.mate_mutate_methods.MutateMethods.drop_parts",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_ألحق_أجزاء": "pathlib_mate.mate_mutate_methods.MutateMethods.append_parts",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_احذف": "pathlib_mate.mate_mutate_methods.MutateMethods.remove",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_احذف_يف_يكسيستس": "pathlib_mate.mate_mutate_methods.MutateMethods.remove_if_exists",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_تشانج": "pathlib_mate.mate_mutate_methods.MutateMethods.change",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_دير_هير": "pathlib_mate.mate_mutate_methods.MutateMethods.dir_here",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_كوبيتو": "pathlib_mate.mate_mutate_methods.MutateMethods.copyto",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_مكدير_يف_نوت_يكسيستس": "pathlib_mate.mate_mutate_methods.MutateMethods.mkdir_if_not_exists",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_موفيتو": "pathlib_mate.mate_mutate_methods.MutateMethods.moveto",
    "باثليب_مات_مات_موتات_ميثودس_موتات_ميثودس_هل_نوت_يكسيست_ور_الو_وفيروريت": "pathlib_mate.mate_mutate_methods.MutateMethods.is_not_exist_or_allow_overwrite",
    "باثليب_مات_مات_هاشيس_ميثودس_هاشيس_ميثودس": "pathlib_mate.mate_hashes_methods.HashesMethods",
    "باثليب_مات_مات_هاشيس_ميثودس_هاشيس_ميثودس_جلب_بارتيال_شا_256": "pathlib_mate.mate_hashes_methods.HashesMethods.get_partial_sha256",
    "باثليب_مات_مات_هاشيس_ميثودس_هاشيس_ميثودس_جلب_بارتيال_شا_512": "pathlib_mate.mate_hashes_methods.HashesMethods.get_partial_sha512",
    "باثليب_مات_مات_هاشيس_ميثودس_هاشيس_ميثودس_جلب_بارتيال_مد_5": "pathlib_mate.mate_hashes_methods.HashesMethods.get_partial_md5",
    "باثليب_مات_نص_ينكود_ديكود_هيكستر": "pathlib_mate.str_encode.decode_hexstr",
    "باثليب_مات_نص_ينكود_ينكود_هيكستر": "pathlib_mate.str_encode.encode_hexstr",
    "باثليب_مات_هاشيس_جلب_ملف_فينجيربرينت": "pathlib_mate.hashes.get_file_fingerprint",
    "باثليب_مات_هاشيس_جلب_نص_فينجيربرينت": "pathlib_mate.hashes.get_text_fingerprint",
    "باثليب_مات_هاشيس_شا_256_ملف": "pathlib_mate.hashes.sha256file",
    "باثليب_مات_هاشيس_شا_512_ملف": "pathlib_mate.hashes.sha512file",
    "باثليب_مات_هاشيس_مد_5_ملف": "pathlib_mate.hashes.md5file",
    "باثليب_مات_هيلبير_بارس_بيانات_حجم": "pathlib_mate.helper.parse_data_size",
    "باثليب_مات_هيلبير_ريبر_بيانات_حجم": "pathlib_mate.helper.repr_data_size",
    "باثليب_مات_هيلبير_ينسور_قائمة": "pathlib_mate.helper.ensure_list",
    "باثليب_مات_هيلبير_ينسور_نص": "pathlib_mate.helper.ensure_str",
}

PATHLIB_MATE_CONSTS = {
    "باثليب_مات_باثليب_2_EBADF": "pathlib_mate.pathlib2.EBADF",
    "باثليب_مات_باثليب_2_EPERM": "pathlib_mate.pathlib2.EPERM",
    "باثليب_مات_باثليب_2_يكسيس": "pathlib_mate.pathlib2.EACCES",
    "باثليب_مات_باثليب_2_يكسيست": "pathlib_mate.pathlib2.EEXIST",
    "باثليب_مات_باثليب_2_ينفال": "pathlib_mate.pathlib2.EINVAL",
    "باثليب_مات_باثليب_2_ينوتدير": "pathlib_mate.pathlib2.ENOTDIR",
    "باثليب_مات_باثليب_2_ينوينت": "pathlib_mate.pathlib2.ENOENT",
    "باثليب_مات_فيندور_سيكس_PY2": "pathlib_mate.vendor.six.PY2",
    "باثليب_مات_فيندور_سيكس_PY3": "pathlib_mate.vendor.six.PY3",
    "باثليب_مات_فيندور_سيكس_PY34": "pathlib_mate.vendor.six.PY34",
    "باثليب_مات_فيندور_سيكس_أقصى_حجم": "pathlib_mate.vendor.six.MAXSIZE",
    "باثليب_مات_فيندور_فيليوتيلس_FULL_PERMS": "pathlib_mate.vendor.fileutils.FULL_PERMS",
    "باثليب_مات_فيندور_فيليوتيلس_RW_PERMS": "pathlib_mate.vendor.fileutils.RW_PERMS",
    "باثليب_مات_مات_اتر_اكسيسور_TYPE_تشيكينج": "pathlib_mate.mate_attr_accessor.TYPE_CHECKING",
    "باثليب_مات_مات_تول_بوكس_TYPE_تشيكينج": "pathlib_mate.mate_tool_box.TYPE_CHECKING",
    "باثليب_مات_مات_تول_بوكس_اضمم_TYPE_تشيكينج": "pathlib_mate.mate_tool_box_zip.TYPE_CHECKING",
    "باثليب_مات_مات_تول_بوكس_اضمم_ZIP_ديفلاتيد": "pathlib_mate.mate_tool_box_zip.ZIP_DEFLATED",
    "باثليب_مات_مات_تول_بوكس_اضمم_ZIP_ستوريد": "pathlib_mate.mate_tool_box_zip.ZIP_STORED",
    "باثليب_مات_مات_مسار_فيلتيرس_TYPE_تشيكينج": "pathlib_mate.mate_path_filters.TYPE_CHECKING",
    "باثليب_مات_مات_موتات_ميثودس_TYPE_تشيكينج": "pathlib_mate.mate_mutate_methods.TYPE_CHECKING",
    "باثليب_مات_مات_هاشيس_ميثودس_TYPE_تشيكينج": "pathlib_mate.mate_hashes_methods.TYPE_CHECKING",
    "باثليب_مات_هاشيس_افتراضي_CHUNK_SIZE": "pathlib_mate.hashes.DEFAULT_CHUNK_SIZE",
}

IMPORT_MODULES = ['pathlib_mate', 'pathlib_mate.hashes', 'pathlib_mate.helper', 'pathlib_mate.mate_attr_accessor', 'pathlib_mate.mate_hashes_methods', 'pathlib_mate.mate_mutate_methods', 'pathlib_mate.mate_path_filters', 'pathlib_mate.mate_tool_box', 'pathlib_mate.mate_tool_box_zip', 'pathlib_mate.pathlib2', 'pathlib_mate.str_encode', 'pathlib_mate.vendor.fileutils', 'pathlib_mate.vendor.pytest_cov_helper', 'pathlib_mate.vendor.six']
IMPORT_CHECK = r"(?<![\w.])(?:pathlib_mate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHLIB_MATE_HELP = [
    "# pathlib_mate - مكتبة pathlib_mate للغة APL",
]

_PATHLIB_MATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathlib_mate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHLIB_MATE_CONSTS:
        return PATHLIB_MATE_CONSTS[word]
    if word in PATHLIB_MATE_FUNCS:
        return PATHLIB_MATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHLIB_MATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHLIB_MATE_TOKEN.sub(_pathlib_mate_replace, text)
