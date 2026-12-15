package app.aemu.core

/** Host routing policy; never turns the user's GPU setting off. */
object GuestGraphicsPolicy {
    fun autoAngle(hostApi: Int, kkEngine: Boolean, guestApi: Int, brand: String, skin: String, gpu: Boolean): Boolean {
        if (hostApi < 37 || !kkEngine || guestApi < 19 || !gpu) return false
        // The legacy Sense 4.4 compositor has previously crashed on the automatic in-process bridge.
        // Retain the independent hardware-backed renderer instead; explicit glopen overrides are unaffected.
        val legacySense = guestApi == 19 && (brand.contains("htc", ignoreCase = true) || skin.contains("HTC Sense", ignoreCase = true))
        return !legacySense
    }
}
