Last updated: 2026-12-07

# مكتبة executor للغة APL

مكتبة executor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `executor`.

## التثبيت

```
عمار مكتبة تحميل executor
```

أو من داخل مشروعك:

```apl
استورد executor
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `executor`، فلازم تكون متسطبة:

```
pip install executor
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 115، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكسيكوتور_بروسيس_بروسيس_تيرميناتيون_فيليد` | `executor.process.ProcessTerminationFailed` | دالة |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس` | `executor.process.ControllableProcess` | دالة |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_انتظار_فور_بروسيس` | `executor.process.ControllableProcess.wait_for_process` | دالة |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_تيرمينات` | `executor.process.ControllableProcess.terminate` | دالة |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_تيرمينات_هيلبير` | `executor.process.ControllableProcess.terminate_helper` | دالة |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_كيل` | `executor.process.ControllableProcess.kill` | دالة |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_كيل_هيلبير` | `executor.process.ControllableProcess.kill_helper` | دالة |
| `يكسيكوتور_تشروت_تشانج_روت_كوماند` | `executor.chroot.ChangeRootCommand` | دالة |
| `يكسيكوتور_تكب_انتظار_ونتيل_كونيكتيد` | `executor.tcp.WaitUntilConnected` | دالة |
| `يكسيكوتور_تكب_انتظار_ونتيل_كونيكتيد_انتظار_ونتيل_كونيكتيد` | `executor.tcp.WaitUntilConnected.wait_until_connected` | دالة |
| `يكسيكوتور_تكب_مهلة_خطأ` | `executor.tcp.TimeoutError` | دالة |
| `يكسيكوتور_تكب_يفيميرال_TCP_سيرفير` | `executor.tcp.EphemeralTCPServer` | دالة |
| `يكسيكوتور_تكب_يفيميرال_TCP_سيرفير_بدء` | `executor.tcp.EphemeralTCPServer.start` | دالة |
| `يكسيكوتور_تكب_يفيميرال_بورت_الوكاتور` | `executor.tcp.EphemeralPortAllocator` | دالة |
| `يكسيكوتور_جلب_سيرتش_مسار` | `executor.get_search_path` | دالة |
| `يكسيكوتور_جلب_مسار_يكستينسيونس` | `executor.get_path_extensions` | دالة |
| `يكسيكوتور_ستشروت_سيكور_تشانج_روت_كوماند` | `executor.schroot.SecureChangeRootCommand` | دالة |
| `يكسيكوتور_سش_سيرفير_SSH_سيرفير` | `executor.ssh.server.SSHServer` | دالة |
| `يكسيكوتور_سش_سيرفير_SSH_سيرفير_بدء` | `executor.ssh.server.SSHServer.start` | دالة |
| `يكسيكوتور_سش_سيرفير_SSH_سيرفير_جينيرات_إعداد` | `executor.ssh.server.SSHServer.generate_config` | دالة |
| `يكسيكوتور_سش_سيرفير_SSH_سيرفير_جينيرات_مفتاح_ملف` | `executor.ssh.server.SSHServer.generate_key_file` | دالة |
| `يكسيكوتور_سش_سيرفير_SSH_سيرفير_كلينوب` | `executor.ssh.server.SSHServer.cleanup` | دالة |
| `يكسيكوتور_سش_كلينت_ريموت` | `executor.ssh.client.remote` | دالة |
| `يكسيكوتور_سش_كلينت_ريموت_اكاونت` | `executor.ssh.client.RemoteAccount` | دالة |
| `يكسيكوتور_سش_كلينت_ريموت_كوماند` | `executor.ssh.client.RemoteCommand` | دالة |
| `يكسيكوتور_سش_كلينت_ريموت_كوماند_بول` | `executor.ssh.client.RemoteCommandPool` | دالة |
| `يكسيكوتور_سش_كلينت_ريموت_كوماند_فيليد` | `executor.ssh.client.RemoteCommandFailed` | دالة |
| `يكسيكوتور_سش_كلينت_ريموت_كوماند_نوت_فاوند` | `executor.ssh.client.RemoteCommandNotFound` | دالة |
| `يكسيكوتور_سش_كلينت_ريموت_كونيكت_فيليد` | `executor.ssh.client.RemoteConnectFailed` | دالة |
| `يكسيكوتور_سش_كلينت_سيكور_تونيل` | `executor.ssh.client.SecureTunnel` | دالة |
| `يكسيكوتور_سش_كلينت_سيكور_تونيل_بدء` | `executor.ssh.client.SecureTunnel.start` | دالة |
| `يكسيكوتور_سش_كلينت_فوريتش` | `executor.ssh.client.foreach` | دالة |
| `يكسيكوتور_فاليدات_يونيك_كلاس` | `executor.validate_ionice_class` | دالة |
| `يكسيكوتور_كلي_ابلي_فودج_عامل` | `executor.cli.apply_fudge_factor` | دالة |
| `يكسيكوتور_كلي_جلب_قفل_مسار` | `executor.cli.get_lock_path` | دالة |
| `يكسيكوتور_كلي_شغّل_كوماند` | `executor.cli.run_command` | دالة |
| `يكسيكوتور_كلي_كوماند_تيميد_اوت` | `executor.cli.CommandTimedOut` | دالة |
| `يكسيكوتور_كلي_مين` | `executor.cli.main` | دالة |
| `يكسيكوتور_كوت` | `executor.quote` | دالة |
| `يكسيكوتور_كوماند_نوت_فاوند` | `executor.CommandNotFound` | دالة |
| `يكسيكوتور_كونتيكستس_إنشاء_كونتيكست` | `executor.contexts.create_context` | دالة |
| `يكسيكوتور_كونتيكستس_تشانج_روت_كونتيكست` | `executor.contexts.ChangeRootContext` | دالة |
| `يكسيكوتور_كونتيكستس_تشانج_روت_كونتيكست_جلب_خيارات` | `executor.contexts.ChangeRootContext.get_options` | دالة |
| `يكسيكوتور_كونتيكستس_ريموت_كونتيكست` | `executor.contexts.RemoteContext` | دالة |
| `يكسيكوتور_كونتيكستس_ريموت_كونتيكست_جلب_خيارات` | `executor.contexts.RemoteContext.get_options` | دالة |
| `يكسيكوتور_كونتيكستس_سيكور_تشانج_روت_كونتيكست` | `executor.contexts.SecureChangeRootContext` | دالة |
| `يكسيكوتور_كونتيكستس_سيكور_تشانج_روت_كونتيكست_جلب_خيارات` | `executor.contexts.SecureChangeRootContext.get_options` | دالة |
| `يكسيكوتور_كونتيكستس_لوكال_كونتيكست` | `executor.contexts.LocalContext` | دالة |
| `يكسيكوتور_كونتيكستس_لوكال_كونتيكست_جلوب` | `executor.contexts.LocalContext.glob` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست` | `executor.contexts.AbstractContext` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_اتوميك_اكتب` | `executor.contexts.AbstractContext.atomic_write` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_اقرأ_ملف` | `executor.contexts.AbstractContext.read_file` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_اكتب_ملف` | `executor.contexts.AbstractContext.write_file` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_بدء_ينتيراكتيف_شيل` | `executor.contexts.AbstractContext.start_interactive_shell` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_بريبار` | `executor.contexts.AbstractContext.prepare` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_بريبار_كوماند` | `executor.contexts.AbstractContext.prepare_command` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_بريبار_ينتيراكتيف_شيل` | `executor.contexts.AbstractContext.prepare_interactive_shell` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_تيست` | `executor.contexts.AbstractContext.test` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_جد_بروجرام` | `executor.contexts.AbstractContext.find_program` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_جد_تشروتس` | `executor.contexts.AbstractContext.find_chroots` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_جلب_خيارات` | `executor.contexts.AbstractContext.get_options` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_جلوب` | `executor.contexts.AbstractContext.glob` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_قائمة_ينتريس` | `executor.contexts.AbstractContext.list_entries` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_كابتور` | `executor.contexts.AbstractContext.capture` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_كلينوب` | `executor.contexts.AbstractContext.cleanup` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_ميرج_خيارات` | `executor.contexts.AbstractContext.merge_options` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_ديريكتوري` | `executor.contexts.AbstractContext.is_directory` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_ريدابل` | `executor.contexts.AbstractContext.is_readable` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_ملف` | `executor.contexts.AbstractContext.is_file` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_وريتابل` | `executor.contexts.AbstractContext.is_writable` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_هل_يكسيكوتابل` | `executor.contexts.AbstractContext.is_executable` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_يكسيستس` | `executor.contexts.AbstractContext.exists` | دالة |
| `يكسيكوتور_كونتيكستس_مجرد_كونتيكست_يكسيكوت` | `executor.contexts.AbstractContext.execute` | دالة |
| `يكسيكوتور_كونتيكستس_نورماليز_ميرور_ورل` | `executor.contexts.normalize_mirror_url` | دالة |
| `يكسيكوتور_كونكورينت_كوماند_بول` | `executor.concurrent.CommandPool` | دالة |
| `يكسيكوتور_كونكورينت_كوماند_بول_أضف` | `executor.concurrent.CommandPool.add` | دالة |
| `يكسيكوتور_كونكورينت_كوماند_بول_تيرمينات` | `executor.concurrent.CommandPool.terminate` | دالة |
| `يكسيكوتور_كونكورينت_كوماند_بول_جلب_سبينير` | `executor.concurrent.CommandPool.get_spinner` | دالة |
| `يكسيكوتور_كونكورينت_كوماند_بول_سباون` | `executor.concurrent.CommandPool.spawn` | دالة |
| `يكسيكوتور_كونكورينت_كوماند_بول_شغّل` | `executor.concurrent.CommandPool.run` | دالة |
| `يكسيكوتور_كونكورينت_كوماند_بول_فيليد` | `executor.concurrent.CommandPoolFailed` | دالة |
| `يكسيكوتور_كونكورينت_كوماند_بول_كوليكت` | `executor.concurrent.CommandPool.collect` | دالة |
| `يكسيكوتور_مخزّن_تدفق` | `executor.CachedStream` | دالة |
| `يكسيكوتور_مخزّن_تدفق_بريبار_اوتبوت` | `executor.CachedStream.prepare_output` | دالة |
| `يكسيكوتور_مخزّن_تدفق_بريبار_تيمبوراري_ملف` | `executor.CachedStream.prepare_temporary_file` | دالة |
| `يكسيكوتور_مخزّن_تدفق_بريبار_ينبوت` | `executor.CachedStream.prepare_input` | دالة |
| `يكسيكوتور_مخزّن_تدفق_حمّل` | `executor.CachedStream.load` | دالة |
| `يكسيكوتور_مخزّن_تدفق_ريديريكت` | `executor.CachedStream.redirect` | دالة |
| `يكسيكوتور_مخزّن_تدفق_ريسيت` | `executor.CachedStream.reset` | دالة |
| `يكسيكوتور_مخزّن_تدفق_فيناليز` | `executor.CachedStream.finalize` | دالة |
| `يكسيكوتور_مخزّن_تدفق_كلينوب` | `executor.CachedStream.cleanup` | دالة |
| `يكسيكوتور_هل_يكسيكوتابل` | `executor.is_executable` | دالة |
| `يكسيكوتور_وهيتش` | `executor.which` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند` | `executor.ExternalCommand` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_اسينك_فجيت` | `executor.ExternalCommand.async_fget` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_اسينك_فديل` | `executor.ExternalCommand.async_fdel` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_اسينك_فسيت` | `executor.ExternalCommand.async_fset` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_انتظار` | `executor.ExternalCommand.wait` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_بدء` | `executor.ExternalCommand.start` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_بدء_ونك` | `executor.ExternalCommand.start_once` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_بريفيكس_شيل_كوماند` | `executor.ExternalCommand.prefix_shell_command` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_تشيك_إعادة_محاولة_الويد` | `executor.ExternalCommand.check_retry_allowed` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_تشيك_يرورس` | `executor.ExternalCommand.check_errors` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_تيرمينات_هيلبير` | `executor.ExternalCommand.terminate_helper` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_جلب_ديكوديد_اوتبوت` | `executor.ExternalCommand.get_decoded_output` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_حمّل_اوتبوت` | `executor.ExternalCommand.load_output` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_ريدوك_شيل_كوماند` | `executor.ExternalCommand.reduce_shell_command` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_ريسيت` | `executor.ExternalCommand.reset` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_فورمات_خطأ_ميساج` | `executor.ExternalCommand.format_error_message` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_فيليد` | `executor.ExternalCommandFailed` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_كلينوب` | `executor.ExternalCommand.cleanup` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_كيل_هيلبير` | `executor.ExternalCommand.kill_helper` | دالة |
| `يكسيكوتور_يكستيرنال_كوماند_ينفوك_يفينت_رد_نداء` | `executor.ExternalCommand.invoke_event_callback` | دالة |
| `يكسيكوتور_يكسيكوت` | `executor.execute` | دالة |
| `يكسيكوتور_يكسيكوت_بريباريد` | `executor.execute_prepared` | دالة |
| `يكسيكوتور_IS_نوافذ` | `executor.IS_WINDOWS` | ثابت |
| `يكسيكوتور_افتراضي_SHELL` | `executor.DEFAULT_SHELL` | ثابت |
| `يكسيكوتور_افتراضي_وركينج_ديريكتوري` | `executor.DEFAULT_WORKING_DIRECTORY` | ثابت |
| `يكسيكوتور_افتراضي_ينكودينج` | `executor.DEFAULT_ENCODING` | ثابت |
| `يكسيكوتور_بروسيس_افتراضي_مهلة` | `executor.process.DEFAULT_TIMEOUT` | ثابت |
| `يكسيكوتور_تشروت_افتراضي_SHELL` | `executor.chroot.DEFAULT_SHELL` | ثابت |
| `يكسيكوتور_تشروت_افتراضي_وركينج_ديريكتوري` | `executor.chroot.DEFAULT_WORKING_DIRECTORY` | ثابت |
| `يكسيكوتور_تشروت_تشروت_بروجرام_NAME` | `executor.chroot.CHROOT_PROGRAM_NAME` | ثابت |
| `يكسيكوتور_ستشروت_افتراضي_ناميسباك` | `executor.schroot.DEFAULT_NAMESPACE` | ثابت |
| `يكسيكوتور_ستشروت_افتراضي_وركينج_ديريكتوري` | `executor.schroot.DEFAULT_WORKING_DIRECTORY` | ثابت |
| `يكسيكوتور_ستشروت_ستشروت_بروجرام_NAME` | `executor.schroot.SCHROOT_PROGRAM_NAME` | ثابت |
| `يكسيكوتور_سش_سيرفير_SSHD_بروجرام_NAME` | `executor.ssh.server.SSHD_PROGRAM_NAME` | ثابت |
| `يكسيكوتور_سش_كلينت_SSH_ERROR_ستاتوس` | `executor.ssh.client.SSH_ERROR_STATUS` | ثابت |
| `يكسيكوتور_سش_كلينت_SSH_بروجرام_NAME` | `executor.ssh.client.SSH_PROGRAM_NAME` | ثابت |
| `يكسيكوتور_سش_كلينت_افتراضي_كونكورينسي` | `executor.ssh.client.DEFAULT_CONCURRENCY` | ثابت |
| `يكسيكوتور_سش_كلينت_افتراضي_كونيكت_مهلة` | `executor.ssh.client.DEFAULT_CONNECT_TIMEOUT` | ثابت |
| `يكسيكوتور_سش_كلينت_افتراضي_وركينج_ديريكتوري` | `executor.ssh.client.DEFAULT_WORKING_DIRECTORY` | ثابت |
| `يكسيكوتور_سش_كلينت_كوماند_NOT_FOUND_ستاتوس` | `executor.ssh.client.COMMAND_NOT_FOUND_STATUS` | ثابت |
| `يكسيكوتور_كلي_LOCKS_ديريكتوري` | `executor.cli.LOCKS_DIRECTORY` | ثابت |
| `يكسيكوتور_كلي_ينتيروبت_FILE` | `executor.cli.INTERRUPT_FILE` | ثابت |
| `يكسيكوتور_كوماند_NOT_FOUND_ستاتوس` | `executor.COMMAND_NOT_FOUND_STATUS` | ثابت |
| `يكسيكوتور_كونتيكستس_PY2` | `executor.contexts.PY2` | ثابت |
| `يكسيكوتور_كونتيكستس_افتراضي_SHELL` | `executor.contexts.DEFAULT_SHELL` | ثابت |
| `يكسيكوتور_كونتيكستس_افتراضي_ناميسباك` | `executor.contexts.DEFAULT_NAMESPACE` | ثابت |
| `يكسيكوتور_كونتيكستس_ستشروت_بروجرام_NAME` | `executor.contexts.SCHROOT_PROGRAM_NAME` | ثابت |
