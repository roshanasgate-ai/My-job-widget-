import zipfile

files = {
    "settings.gradle": """pluginManagement {
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories { google(); mavenCentral() }
}
rootProject.name = "NALCOShiftWidget2027"
include ':app'
""",

    "build.gradle": """plugins {
    id 'com.android.application' version '8.5.2' apply false
    id 'org.jetbrains.kotlin.android' version '1.9.24' apply false
}
""",

    "gradle.properties": """org.gradle.jvmargs=-Xmx2048m
android.useAndroidX=true
kotlin.code.style=official
""",

    "app/build.gradle": """plugins {
    id 'com.android.application'
    id 'org.jetbrains.kotlin.android'
}

android {
    namespace 'com.nalco.shiftwidget'
    compileSdk 34

    defaultConfig {
        applicationId "com.nalco.shiftwidget"
        minSdk 26
        targetSdk 34
        versionCode 1
        versionName "1.0"
    }

    buildTypes {
        release {
            minifyEnabled false
        }
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = '17'
    }
}

dependencies {
    implementation 'androidx.core:core-ktx:1.13.1'
    implementation 'androidx.appcompat:appcompat:1.7.0'
}
""",

    "app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application
        android:allowBackup="true"
        android:label="NALCO Shift 2027"
        android:supportsRtl="true"
        android:theme="@style/Theme.AppCompat.DayNight.Dialog">

        <activity
            android:name=".ShiftWidgetConfigActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_CONFIGURE" />
            </intent-filter>
        </activity>

        <receiver
            android:name=".ShiftWidgetProvider"
            android:exported="true">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
            </intent-filter>
            <meta-data
                android:name="android.appwidget.provider"
                android:resource="@xml/shift_widget_info" />
        </receiver>
    </application>
</manifest>
""",

    "app/src/main/res/drawable/bg_ios_glass.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#731C1C1E" />
    <corners android:radius="24dp" />
    <stroke android:width="1dp" android:color="#33FFFFFF" />
</shape>
""",

    "app/src/main/res/xml/shift_widget_info.xml": """<?xml version="1.0" encoding="utf-8"?>
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:minWidth="250dp"
    android:minHeight="110dp"
    android:updatePeriodMillis="1800000"
    android:initialLayout="@layout/widget_shift"
    android:configure="com.nalco.shiftwidget.ShiftWidgetConfigActivity"
    android:resizeMode="horizontal|vertical"
    android:widgetCategory="home_screen" />
""",

    "app/src/main/res/layout/widget_shift.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/widget_root"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:background="@drawable/bg_ios_glass"
    android:orientation="vertical"
    android:padding="14dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:gravity="center_vertical"
        android:paddingBottom="6dp">

        <TextView
            android:id="@+id/tv_title"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:text="NALCO CPP • 2027"
            android:textColor="#E6FFFFFF"
            android:textSize="12sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/tv_holiday_status"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:textColor="#FFD60A"
            android:textSize="11sp"
            android:textStyle="bold" />
    </LinearLayout>

    <TextView
        android:id="@+id/tv_shift_body"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:fontFamily="monospace"
        android:lineSpacingExtra="3dp"
        android:textColor="#FFFFFF"
        android:textSize="12sp" />
</LinearLayout>
""",

    "app/src/main/res/layout/activity_config.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="vertical"
    android:padding="20dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Select Shift Group"
        android:textSize="18sp"
        android:textStyle="bold"
        android:paddingBottom="12dp" />

    <Spinner
        android:id="@+id/spinner_group"
        android:layout_width="match_parent"
        android:layout_height="48dp" />

    <Button
        android:id="@+id/btn_save"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:text="Save Widget" />
</LinearLayout>
""",

    "app/src/main/java/com/nalco/shiftwidget/ShiftData2027.kt": """package com.nalco.shiftwidget

import java.time.LocalDate
import java.time.temporal.ChronoUnit

enum class GroupType(val label: String, val pattern: String) {
    EXE_1("EXE Gr-1", "AABBBCCOGAAABBCCOOGAABBCCCOG"),
    EXE_2("EXE Gr-2", "OGAAABBCCOOGAABBCCCOGAABBBCC"),
    EXE_3("EXE Gr-3", "CCOOGAABBCCCOGAABBBCCOGAAABB"),
    EXE_4("EXE Gr-4", "BBCCCOGAABBBCCOGAAABBCCOOGAA"),
    NON_EXE_1("Non-EXE Gr-1", "AAAOCCBBBGAAOCCCBBGAAOOCCBBG"),
    NON_EXE_2("Non-EXE Gr-2", "BBGAAOCCCBBGAAOOCCBBGAAAOCCB"),
    NON_EXE_3("Non-EXE Gr-3", "CCBBGAAOOCCBBGAAAOCCBBBGAAOC"),
    NON_EXE_4("Non-EXE Gr-4", "OOCCBBGAAAOCCBBBGAAOCCCBBGAA")
}

object ShiftData2027 {
    private val ANCHOR_DATE = LocalDate.of(2026, 12, 31)

    private val publicHolidays = setOf(
        "01-15", "01-26", "03-10", "03-23", "05-01",
        "07-05", "08-15", "10-02", "10-09", "12-25"
    )

    private val restrictedHolidays = setOf(
        "01-01","01-12","01-13","01-14","01-18","01-22","01-23","01-27",
        "02-11","02-13","02-17","02-19","02-20",
        "03-06","03-07","03-17","03-18","03-22","03-26","03-27",
        "04-01","04-02","04-14","04-15","04-17","04-19","04-20",
        "05-02","05-09","05-15","05-16","05-17","05-20",
        "06-01","06-04","06-09","06-14","06-15","06-16","06-18","06-21","06-30",
        "07-04","07-09","07-13","07-17","07-23",
        "08-02","08-17","08-24",
        "09-04","09-05","09-11","09-12","09-17","09-30",
        "10-06","10-07","10-08","10-11","10-14","10-15","10-25","10-27","10-29","10-31",
        "11-04","11-07","11-12","11-14","11-15","11-17","11-21","11-24",
        "12-11","12-13","12-15","12-16","12-24","12-31"
    )

    fun getShift(date: LocalDate, group: GroupType): Char {
        val days = ChronoUnit.DAYS.between(ANCHOR_DATE, date)
        val index = (((days % 28) + 28) % 28).toInt()
        return group.pattern[index]
    }

    fun getHolidayTag(date: LocalDate): String {
        if (date.year != 2027) return ""
        val key = String.format("%02d-%02d", date.monthValue, date.dayOfMonth)
        return when {
            key in publicHolidays -> "PH"
            key in restrictedHolidays -> "RH"
            else -> ""
        }
    }
}
""",

    "app/src/main/java/com/nalco/shiftwidget/ShiftWidgetProvider.kt": """package com.nalco.shiftwidget

import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.Context
import android.content.Intent
import android.widget.RemoteViews
import java.time.LocalDate

class ShiftWidgetProvider : AppWidgetProvider() {

    override fun onUpdate(context: Context, manager: AppWidgetManager, ids: IntArray) {
        for (appWidgetId in ids) {
            updateWidget(context, manager, appWidgetId)
        }
    }

    companion object {
        fun updateWidget(context: Context, manager: AppWidgetManager, widgetId: Int) {
            val prefs = context.getSharedPreferences("shift_widget_prefs", Context.MODE_PRIVATE)
            val mode = prefs.getString("mode_$widgetId", "EXE_4") ?: "EXE_4"

            val today = LocalDate.now()
            val yest = today.minusDays(1)
            val tom = today.plusDays(1)

            val views = RemoteViews(context.packageName, R.layout.widget_shift)

            val holText = listOf("Y" to yest, "T" to today, "Tm" to tom)
                .mapNotNull { (lbl, d) ->
                    val tag = ShiftData2027.getHolidayTag(d)
                    if (tag.isNotEmpty()) "$lbl:$tag" else null
                }.joinToString(" • ")
            views.setTextViewText(R.id.tv_holiday_status, holText)

            val sb = StringBuilder()
            sb.append(String.format("%-12s %3s  %3s  %3s\\n", "GROUP", "YST", "TDY", "TMR"))
            sb.append("─────────────────────────\\n")

            val groupsToShow = if (mode == "ALL") {
                GroupType.values().toList()
            } else {
                listOf(GroupType.valueOf(mode))
            }

            for (g in groupsToShow) {
                val sY = ShiftData2027.getShift(yest, g)
                val sT = ShiftData2027.getShift(today, g)
                val sTm = ShiftData2027.getShift(tom, g)
                sb.append(String.format("%-12s  %c   [%c]   %c\\n", g.label, sY, sT, sTm))
            }

            views.setTextViewText(
                R.id.tv_title,
                if (mode == "ALL") "NALCO • ALL SHIFTS" else "NALCO • ${GroupType.valueOf(mode).label}"
            )
            views.setTextViewText(R.id.tv_shift_body, sb.toString().trimEnd())

            val intent = Intent(context, ShiftWidgetConfigActivity::class.java).apply {
                putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, widgetId)
            }
            val pi = PendingIntent.getActivity(
                context, widgetId, intent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            views.setOnClickPendingIntent(R.id.widget_root, pi)

            manager.updateAppWidget(widgetId, views)
        }
    }
}
""",

    "app/src/main/java/com/nalco/shiftwidget/ShiftWidgetConfigActivity.kt": """package com.nalco.shiftwidget

import android.appwidget.AppWidgetManager
import android.content.Context
import android.content.Intent
import android.os.Bundle
import android.widget.ArrayAdapter
import android.widget.Button
import android.widget.Spinner
import androidx.appcompat.app.AppCompatActivity

class ShiftWidgetConfigActivity : AppCompatActivity() {

    private var appWidgetId = AppWidgetManager.INVALID_APPWIDGET_ID

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setResult(RESULT_CANCELED)
        setContentView(R.layout.activity_config)

        appWidgetId = intent?.extras?.getInt(
            AppWidgetManager.EXTRA_APPWIDGET_ID,
            AppWidgetManager.INVALID_APPWIDGET_ID
        ) ?: AppWidgetManager.INVALID_APPWIDGET_ID

        if (appWidgetId == AppWidgetManager.INVALID_APPWIDGET_ID) {
            finish()
            return
        }

        val options = listOf("ALL" to "All 8 Groups") + GroupType.values().map { it.name to it.label }
        val spinner = findViewById<Spinner>(R.id.spinner_group)
        spinner.adapter = ArrayAdapter(this, android.R.layout.simple_spinner_dropdown_item, options.map { it.second })

        findViewById<Button>(R.id.btn_save).setOnClickListener {
            val selectedKey = options[spinner.selectedItemPosition].first
            getSharedPreferences("shift_widget_prefs", Context.MODE_PRIVATE)
                .edit()
                .putString("mode_$appWidgetId", selectedKey)
                .apply()

            val manager = AppWidgetManager.getInstance(this)
            ShiftWidgetProvider.updateWidget(this, manager, appWidgetId)

            val resultValue = Intent().putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, appWidgetId)
            setResult(RESULT_OK, resultValue)
            finish()
        }
    }
}
""",

    ".github/workflows/build-apk.yml": """name: Build Android APK
on: [push, workflow_dispatch]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'
      - uses: gradle/actions/setup-gradle@v3
        with:
          gradle-version: '8.7'
      - name: Build Debug APK
        run: gradle assembleDebug
      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: NALCO-Shift-2027-APK
          path: app/build/outputs/apk/debug/app-debug.apk
"""
}

with zipfile.ZipFile("NALCO_Shift_Widget_2027.zip", "w", zipfile.ZIP_DEFLATED) as zf:
    for path, content in files.items():
        zf.writestr(path, content)

print("Created NALCO_Shift_Widget_2027.zip successfully!")
