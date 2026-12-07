"""مولّد تلقائياً — مكتبة executor لـ APL.

مكتبة executor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية executor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXECUTOR_FUNCS = {
    "يكسيكوتور_بروسيس_بروسيس_تيرميناتيون_فيليد": "executor.process.ProcessTerminationFailed",
    "يكسيكوتور_بروسيس_كونترولابل_بروسيس": "executor.process.ControllableProcess",
    "يكسيكوتور_بروسيس_كونترولابل_بروسيس_انتظار_فور_بروسيس": "executor.process.ControllableProcess.wait_for_process",
    "يكسيكوتور_بروسيس_كونترولابل_بروسيس_تيرمينات": "executor.process.ControllableProcess.terminate",
    "يكسيكوتور_بروسيس_كونترولابل_بروسيس_تيرمينات_هيلبير": "executor.process.ControllableProcess.terminate_helper",
    "يكسيكوتور_بروسيس_كونترولابل_بروسيس_كيل": "executor.process.ControllableProcess.kill",
    "يكسيكوتور_بروسيس_كونترولابل_بروسيس_كيل_هيلبير": "executor.process.ControllableProcess.kill_helper",
    "يكسيكوتور_تشروت_تشانج_روت_كوماند": "executor.chroot.ChangeRootCommand",
    "يكسيكوتور_تكب_انتظار_ونتيل_كونيكتيد": "executor.tcp.WaitUntilConnected",
    "يكسيكوتور_تكب_انتظار_ونتيل_كونيكتيد_انتظار_ونتيل_كونيكتيد": "executor.tcp.WaitUntilConnected.wait_until_connected",
    "يكسيكوتور_تكب_مهلة_خطأ": "executor.tcp.TimeoutError",
    "يكسيكوتور_تكب_يفيميرال_TCP_سيرفير": "executor.tcp.EphemeralTCPServer",
    "يكسيكوتور_تكب_يفيميرال_TCP_سيرفير_بدء": "executor.tcp.EphemeralTCPServer.start",
    "يكسيكوتور_تكب_يفيميرال_بورت_الوكاتور": "executor.tcp.EphemeralPortAllocator",
    "يكسيكوتور_جلب_سيرتش_مسار": "executor.get_search_path",
    "يكسيكوتور_جلب_مسار_يكستينسيونس": "executor.get_path_extensions",
    "يكسيكوتور_ستشروت_سيكور_تشانج_روت_كوماند": "executor.schroot.SecureChangeRootCommand",
    "يكسيكوتور_سش_سيرفير_SSH_سيرفير": "executor.ssh.server.SSHServer",
    "يكسيكوتور_سش_سيرفير_SSH_سيرفير_بدء": "executor.ssh.server.SSHServer.start",
    "يكسيكوتور_سش_سيرفير_SSH_سيرفير_جينيرات_إعداد": "executor.ssh.server.SSHServer.generate_config",
    "يكسيكوتور_سش_سيرفير_SSH_سيرفير_جينيرات_مفتاح_ملف": "executor.ssh.server.SSHServer.generate_key_file",
    "يكسيكوتور_سش_سيرفير_SSH_سيرفير_كلينوب": "executor.ssh.server.SSHServer.cleanup",
    "يكسيكوتور_سش_كلينت_ريموت": "executor.ssh.client.remote",
    "يكسيكوتور_سش_كلينت_ريموت_اكاونت": "executor.ssh.client.RemoteAccount",
    "يكسيكوتور_سش_كلينت_ريموت_كوماند": "executor.ssh.client.RemoteCommand",
    "يكسيكوتور_سش_كلينت_ريموت_كوماند_بول": "executor.ssh.client.RemoteCommandPool",
    "يكسيكوتور_سش_كلينت_ريموت_كوماند_فيليد": "executor.ssh.client.RemoteCommandFailed",
    "يكسيكوتور_سش_كلينت_ريموت_كوماند_نوت_فاوند": "executor.ssh.client.RemoteCommandNotFound",
    "يكسيكوتور_سش_كلينت_ريموت_كونيكت_فيليد": "executor.ssh.client.RemoteConnectFailed",
    "يكسيكوتور_سش_كلينت_سيكور_تونيل": "executor.ssh.client.SecureTunnel",
    "يكسيكوتور_سش_كلينت_سيكور_تونيل_بدء": "executor.ssh.client.SecureTunnel.start",
    "يكسيكوتور_سش_كلينت_فوريتش": "executor.ssh.client.foreach",
    "يكسيكوتور_فاليدات_يونيك_كلاس": "executor.validate_ionice_class",
    "يكسيكوتور_كلي_ابلي_فودج_عامل": "executor.cli.apply_fudge_factor",
    "يكسيكوتور_كلي_جلب_قفل_مسار": "executor.cli.get_lock_path",
    "يكسيكوتور_كلي_شغّل_كوماند": "executor.cli.run_command",
    "يكسيكوتور_كلي_كوماند_تيميد_اوت": "executor.cli.CommandTimedOut",
    "يكسيكوتور_كلي_مين": "executor.cli.main",
    "يكسيكوتور_كوت": "executor.quote",
    "يكسيكوتور_كوماند_نوت_فاوند": "executor.CommandNotFound",
    "يكسيكوتور_كونتيكستس_إنشاء_كونتيكست": "executor.contexts.create_context",
    "يكسيكوتور_كونتيكستس_تشانج_روت_كونتيكست": "executor.contexts.ChangeRootContext",
    "يكسيكوتور_كونتيكستس_تشانج_روت_كونتيكست_جلب_خيارات": "executor.contexts.ChangeRootContext.get_options",
    "يكسيكوتور_كونتيكستس_ريموت_كونتيكست": "executor.contexts.RemoteContext",
    "يكسيكوتور_كونتيكستس_ريموت_كونتيكست_جلب_خيارات": "executor.contexts.RemoteContext.get_options",
    "يكسيكوتور_كونتيكستس_سيكور_تشانج_روت_كونتيكست": "executor.contexts.SecureChangeRootContext",
    "يكسيكوتور_كونتيكستس_سيكور_تشانج_روت_كونتيكست_جلب_خيارات": "executor.contexts.SecureChangeRootContext.get_options",
    "يكسيكوتور_كونتيكستس_لوكال_كونتيكست": "executor.contexts.LocalContext",
    "يكسيكوتور_كونتيكستس_لوكال_كونتيكست_جلوب": "executor.contexts.LocalContext.glob",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست": "executor.contexts.AbstractContext",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_اتوميك_اكتب": "executor.contexts.AbstractContext.atomic_write",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_اقرأ_ملف": "executor.contexts.AbstractContext.read_file",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_اكتب_ملف": "executor.contexts.AbstractContext.write_file",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_بدء_ينتيراكتيف_شيل": "executor.contexts.AbstractContext.start_interactive_shell",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_بريبار": "executor.contexts.AbstractContext.prepare",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_بريبار_كوماند": "executor.contexts.AbstractContext.prepare_command",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_بريبار_ينتيراكتيف_شيل": "executor.contexts.AbstractContext.prepare_interactive_shell",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_تيست": "executor.contexts.AbstractContext.test",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_جد_بروجرام": "executor.contexts.AbstractContext.find_program",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_جد_تشروتس": "executor.contexts.AbstractContext.find_chroots",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_جلب_خيارات": "executor.contexts.AbstractContext.get_options",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_جلوب": "executor.contexts.AbstractContext.glob",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_قائمة_ينتريس": "executor.contexts.AbstractContext.list_entries",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_كابتور": "executor.contexts.AbstractContext.capture",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_كلينوب": "executor.contexts.AbstractContext.cleanup",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_ميرج_خيارات": "executor.contexts.AbstractContext.merge_options",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_ديريكتوري": "executor.contexts.AbstractContext.is_directory",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_ريدابل": "executor.contexts.AbstractContext.is_readable",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_ملف": "executor.contexts.AbstractContext.is_file",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_وريتابل": "executor.contexts.AbstractContext.is_writable",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_يكسيكوتابل": "executor.contexts.AbstractContext.is_executable",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_يكسيستس": "executor.contexts.AbstractContext.exists",
    "يكسيكوتور_كونتيكستس_مجرد_كونتيكست_يكسيكوت": "executor.contexts.AbstractContext.execute",
    "يكسيكوتور_كونتيكستس_نورماليز_ميرور_ورل": "executor.contexts.normalize_mirror_url",
    "يكسيكوتور_كونكورينت_كوماند_بول": "executor.concurrent.CommandPool",
    "يكسيكوتور_كونكورينت_كوماند_بول_أضف": "executor.concurrent.CommandPool.add",
    "يكسيكوتور_كونكورينت_كوماند_بول_تيرمينات": "executor.concurrent.CommandPool.terminate",
    "يكسيكوتور_كونكورينت_كوماند_بول_جلب_سبينير": "executor.concurrent.CommandPool.get_spinner",
    "يكسيكوتور_كونكورينت_كوماند_بول_سباون": "executor.concurrent.CommandPool.spawn",
    "يكسيكوتور_كونكورينت_كوماند_بول_شغّل": "executor.concurrent.CommandPool.run",
    "يكسيكوتور_كونكورينت_كوماند_بول_فيليد": "executor.concurrent.CommandPoolFailed",
    "يكسيكوتور_كونكورينت_كوماند_بول_كوليكت": "executor.concurrent.CommandPool.collect",
    "يكسيكوتور_مخزّن_تدفق": "executor.CachedStream",
    "يكسيكوتور_مخزّن_تدفق_بريبار_اوتبوت": "executor.CachedStream.prepare_output",
    "يكسيكوتور_مخزّن_تدفق_بريبار_تيمبوراري_ملف": "executor.CachedStream.prepare_temporary_file",
    "يكسيكوتور_مخزّن_تدفق_بريبار_ينبوت": "executor.CachedStream.prepare_input",
    "يكسيكوتور_مخزّن_تدفق_حمّل": "executor.CachedStream.load",
    "يكسيكوتور_مخزّن_تدفق_ريديريكت": "executor.CachedStream.redirect",
    "يكسيكوتور_مخزّن_تدفق_ريسيت": "executor.CachedStream.reset",
    "يكسيكوتور_مخزّن_تدفق_فيناليز": "executor.CachedStream.finalize",
    "يكسيكوتور_مخزّن_تدفق_كلينوب": "executor.CachedStream.cleanup",
    "يكسيكوتور_هل_يكسيكوتابل": "executor.is_executable",
    "يكسيكوتور_وهيتش": "executor.which",
    "يكسيكوتور_يكستيرنال_كوماند": "executor.ExternalCommand",
    "يكسيكوتور_يكستيرنال_كوماند_اسينك_فجيت": "executor.ExternalCommand.async_fget",
    "يكسيكوتور_يكستيرنال_كوماند_اسينك_فديل": "executor.ExternalCommand.async_fdel",
    "يكسيكوتور_يكستيرنال_كوماند_اسينك_فسيت": "executor.ExternalCommand.async_fset",
    "يكسيكوتور_يكستيرنال_كوماند_انتظار": "executor.ExternalCommand.wait",
    "يكسيكوتور_يكستيرنال_كوماند_بدء": "executor.ExternalCommand.start",
    "يكسيكوتور_يكستيرنال_كوماند_بدء_ونك": "executor.ExternalCommand.start_once",
    "يكسيكوتور_يكستيرنال_كوماند_بريفيكس_شيل_كوماند": "executor.ExternalCommand.prefix_shell_command",
    "يكسيكوتور_يكستيرنال_كوماند_تشيك_إعادة_محاولة_الويد": "executor.ExternalCommand.check_retry_allowed",
    "يكسيكوتور_يكستيرنال_كوماند_تشيك_يرورس": "executor.ExternalCommand.check_errors",
    "يكسيكوتور_يكستيرنال_كوماند_تيرمينات_هيلبير": "executor.ExternalCommand.terminate_helper",
    "يكسيكوتور_يكستيرنال_كوماند_جلب_ديكوديد_اوتبوت": "executor.ExternalCommand.get_decoded_output",
    "يكسيكوتور_يكستيرنال_كوماند_حمّل_اوتبوت": "executor.ExternalCommand.load_output",
    "يكسيكوتور_يكستيرنال_كوماند_ريدوك_شيل_كوماند": "executor.ExternalCommand.reduce_shell_command",
    "يكسيكوتور_يكستيرنال_كوماند_ريسيت": "executor.ExternalCommand.reset",
    "يكسيكوتور_يكستيرنال_كوماند_فورمات_خطأ_ميساج": "executor.ExternalCommand.format_error_message",
    "يكسيكوتور_يكستيرنال_كوماند_فيليد": "executor.ExternalCommandFailed",
    "يكسيكوتور_يكستيرنال_كوماند_كلينوب": "executor.ExternalCommand.cleanup",
    "يكسيكوتور_يكستيرنال_كوماند_كيل_هيلبير": "executor.ExternalCommand.kill_helper",
    "يكسيكوتور_يكستيرنال_كوماند_ينفوك_يفينت_رد_نداء": "executor.ExternalCommand.invoke_event_callback",
    "يكسيكوتور_يكسيكوت": "executor.execute",
    "يكسيكوتور_يكسيكوت_بريباريد": "executor.execute_prepared",
}

EXECUTOR_CONSTS = {
    "يكسيكوتور_IS_نوافذ": "executor.IS_WINDOWS",
    "يكسيكوتور_افتراضي_SHELL": "executor.DEFAULT_SHELL",
    "يكسيكوتور_افتراضي_وركينج_ديريكتوري": "executor.DEFAULT_WORKING_DIRECTORY",
    "يكسيكوتور_افتراضي_ينكودينج": "executor.DEFAULT_ENCODING",
    "يكسيكوتور_بروسيس_افتراضي_مهلة": "executor.process.DEFAULT_TIMEOUT",
    "يكسيكوتور_تشروت_افتراضي_SHELL": "executor.chroot.DEFAULT_SHELL",
    "يكسيكوتور_تشروت_افتراضي_وركينج_ديريكتوري": "executor.chroot.DEFAULT_WORKING_DIRECTORY",
    "يكسيكوتور_تشروت_تشروت_بروجرام_NAME": "executor.chroot.CHROOT_PROGRAM_NAME",
    "يكسيكوتور_ستشروت_افتراضي_ناميسباك": "executor.schroot.DEFAULT_NAMESPACE",
    "يكسيكوتور_ستشروت_افتراضي_وركينج_ديريكتوري": "executor.schroot.DEFAULT_WORKING_DIRECTORY",
    "يكسيكوتور_ستشروت_ستشروت_بروجرام_NAME": "executor.schroot.SCHROOT_PROGRAM_NAME",
    "يكسيكوتور_سش_سيرفير_SSHD_بروجرام_NAME": "executor.ssh.server.SSHD_PROGRAM_NAME",
    "يكسيكوتور_سش_كلينت_SSH_ERROR_ستاتوس": "executor.ssh.client.SSH_ERROR_STATUS",
    "يكسيكوتور_سش_كلينت_SSH_بروجرام_NAME": "executor.ssh.client.SSH_PROGRAM_NAME",
    "يكسيكوتور_سش_كلينت_افتراضي_كونكورينسي": "executor.ssh.client.DEFAULT_CONCURRENCY",
    "يكسيكوتور_سش_كلينت_افتراضي_كونيكت_مهلة": "executor.ssh.client.DEFAULT_CONNECT_TIMEOUT",
    "يكسيكوتور_سش_كلينت_افتراضي_وركينج_ديريكتوري": "executor.ssh.client.DEFAULT_WORKING_DIRECTORY",
    "يكسيكوتور_سش_كلينت_كوماند_NOT_FOUND_ستاتوس": "executor.ssh.client.COMMAND_NOT_FOUND_STATUS",
    "يكسيكوتور_كلي_LOCKS_ديريكتوري": "executor.cli.LOCKS_DIRECTORY",
    "يكسيكوتور_كلي_ينتيروبت_FILE": "executor.cli.INTERRUPT_FILE",
    "يكسيكوتور_كوماند_NOT_FOUND_ستاتوس": "executor.COMMAND_NOT_FOUND_STATUS",
    "يكسيكوتور_كونتيكستس_PY2": "executor.contexts.PY2",
    "يكسيكوتور_كونتيكستس_افتراضي_SHELL": "executor.contexts.DEFAULT_SHELL",
    "يكسيكوتور_كونتيكستس_افتراضي_ناميسباك": "executor.contexts.DEFAULT_NAMESPACE",
    "يكسيكوتور_كونتيكستس_ستشروت_بروجرام_NAME": "executor.contexts.SCHROOT_PROGRAM_NAME",
}

IMPORT_MODULES = ['executor', 'executor.chroot', 'executor.cli', 'executor.concurrent', 'executor.contexts', 'executor.process', 'executor.schroot', 'executor.ssh.client', 'executor.ssh.server', 'executor.tcp']
IMPORT_CHECK = r"(?<![\w.])(?:executor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXECUTOR_HELP = [
    "# executor - مكتبة executor للغة APL",
]

_EXECUTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _executor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXECUTOR_CONSTS:
        return EXECUTOR_CONSTS[word]
    if word in EXECUTOR_FUNCS:
        return EXECUTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXECUTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXECUTOR_TOKEN.sub(_executor_replace, text)
