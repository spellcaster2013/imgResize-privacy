plugins { id("com.android.application") }

android {
    namespace = "com.example.watchface.tactical"
    compileSdk = 34
    defaultConfig {
        applicationId = "com.example.watchface.tactical"
        minSdk = 33          // Wear OS 4+ (Watch8 Classic ships Wear OS 6)
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"
    }
    buildTypes { release { isMinifyEnabled = false } }
}
// Watch Face Format faces contain no code: just resources + manifest.
