package app.aemu

import app.aemu.core.GuestGraphicsPolicy
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class GuestGraphicsPolicyTest {
    @Test fun htcKitKatUsesIndependentGpuRoute() {
        assertFalse(GuestGraphicsPolicy.autoAngle(37, true, 19, "HTC", "HTC Sense", true))
        assertFalse(GuestGraphicsPolicy.autoAngle(37, true, 19, "", "HTC Sense 5.5", true))
    }
    @Test fun otherGuestsKeepExistingAutomaticRoute() {
        assertTrue(GuestGraphicsPolicy.autoAngle(37, true, 19, "Samsung", "TouchWiz", true))
        assertTrue(GuestGraphicsPolicy.autoAngle(37, true, 24, "HTC", "HTC Sense", true))
        assertFalse(GuestGraphicsPolicy.autoAngle(36, true, 19, "Google", "AOSP", true))
        assertFalse(GuestGraphicsPolicy.autoAngle(37, true, 19, "Google", "AOSP", false))
        assertFalse(GuestGraphicsPolicy.autoAngle(37, false, 37, "OPPO", "ColorOS", true))
        assertFalse(GuestGraphicsPolicy.autoAngle(37, true, 18, "Google", "AOSP", true))
    }
}
