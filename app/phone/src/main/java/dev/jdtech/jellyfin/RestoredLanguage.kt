package dev.jdtech.jellyfin

import android.app.Activity
import android.app.LocaleManager
import android.os.Build
import java.util.Locale

/**
 * From Android 13 on the system keeps a screen in the recent apps together with its language. When
 * the language of the app is changed in the phone's settings while the process is gone, the screen
 * comes back in the previous one. Setting the same choice again makes Android correct it.
 */
object RestoredLanguage {
    /**
     * Once per process: afterwards Android changes the language by itself, and the screen must not
     * restart in a loop.
     */
    private var checked = false

    fun correct(screen: Activity) {
        if (checked || Build.VERSION.SDK_INT < Build.VERSION_CODES.TIRAMISU) return
        checked = true
        val manager = screen.getSystemService(LocaleManager::class.java)
        val own = manager.applicationLocales
        val expected = (if (own.isEmpty) manager.systemLocales else own)[0]
        if (outdated(screen.resources.configuration.locales[0], expected)) {
            manager.applicationLocales = own
        }
    }

    /**
     * Whether the screen is in another language than the chosen one or, without a choice, than the
     * phone.
     */
    private fun outdated(screen: Locale?, expected: Locale?): Boolean =
        screen != null && expected != null && screen.stripExtensions() != expected.stripExtensions()
}
