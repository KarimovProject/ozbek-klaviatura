// SPDX-License-Identifier: GPL-3.0-only
package helium314.keyboard

import android.view.inputmethod.EditorInfo
import helium314.keyboard.keyboard.KeyboardElement
import helium314.keyboard.keyboard.KeyboardLayoutSet
import helium314.keyboard.latin.LatinIME
import helium314.keyboard.latin.RichInputMethodSubtype
import helium314.keyboard.latin.utils.SubtypeSettings
import helium314.keyboard.latin.utils.locale
import helium314.keyboard.latin.utils.mainLayoutName
import org.junit.runner.RunWith
import org.robolectric.Robolectric
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

@RunWith(RobolectricTestRunner::class)
@Config(shadows = [ShadowInputMethodManager2::class, ShadowProximityInfo::class])
class UzbekTest {
    private val ime = Robolectric.setupService(LatinIME::class.java)

    @Test fun defaultLanguages() {
        val s = SubtypeSettings.getEnabledSubtypes(true)
        println("OZBEK default: " + s.map { it.locale().toLanguageTag() + "/" + it.mainLayoutName() })
        assertEquals("uzbek", s[0].mainLayoutName())
        assertEquals("ru", s[1].locale().language)
    }

    @Test fun letters() {
        val subtype = SubtypeSettings.getEnabledSubtypes(true)[0]
        for ((element, up) in listOf(KeyboardElement.ALPHABET to false, KeyboardElement.ALPHABET_MANUAL_SHIFTED to true)) {
            val builder = KeyboardLayoutSet.Builder(ime, EditorInfo(), helium314.keyboard.latin.settings.Settings.getValues())
            builder.setSubtype(RichInputMethodSubtype.get(subtype))
            builder.setKeyboardGeometry(1080, 700)
            val keys = builder.build().getKeyboard(element).sortedKeys
            val labels = keys.mapNotNull { it.label }
            println("OZBEK keys: $labels")
            for (c in "abcdefghijklmnopqrstuvwxyzğşöç")
                assertTrue((if (up) c.uppercase() else c.toString()) in labels, "$c up=$up")
            val popups = keys.first { it.label.equals("ç", true) }.popupKeys?.map { it.mLabel }
            println("OZBEK popup: $popups")
            assertTrue("ʼ" in popups.orEmpty())
        }
    }

    @GraphicsMode(GraphicsMode.Mode.NATIVE)
    @Config(qualifiers = "w411dp-h890dp-night-420dpi", sdk = [35])
    @Test fun picture() {
        try {
            val v = ime.onCreateInputView()
            ime.setInputView(v)
            ime.onStartInput(EditorInfo(), false)
            ime.onStartInputView(EditorInfo().apply { inputType = 1 }, false)
            org.robolectric.shadows.ShadowLooper.idleMainLooper()
            val kv = helium314.keyboard.keyboard.KeyboardSwitcher.getInstance().mainKeyboardView!!
            val w = 1080
            v.measure(android.view.View.MeasureSpec.makeMeasureSpec(w, android.view.View.MeasureSpec.EXACTLY), android.view.View.MeasureSpec.makeMeasureSpec(2300, android.view.View.MeasureSpec.AT_MOST))
            v.layout(0, 0, v.measuredWidth, v.measuredHeight)
            println("OZBEK view ${v.measuredWidth}x${v.measuredHeight} kb ${kv.width}x${kv.height}")
            val bmp = android.graphics.Bitmap.createBitmap(v.measuredWidth, v.measuredHeight, android.graphics.Bitmap.Config.ARGB_8888)
            v.draw(android.graphics.Canvas(bmp))
            java.io.FileOutputStream("/tmp/ozbek-klaviatura.png").use { bmp.compress(android.graphics.Bitmap.CompressFormat.PNG, 100, it) }
        } catch (e: Throwable) { println("OZBEK picture failed: $e"); e.printStackTrace(System.out) }
    }
}
