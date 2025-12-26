import streamlit as st
import pandas as pd
from datetime import datetime
import io

# --- 1. ការកំណត់ទំព័រ (Page Config) ---
st.set_page_config(page_title="ប្រព័ន្ធតាមដានរបាយការណ៍", page_icon="📊", layout="wide")

# --- 2. កំណត់ទិន្នន័យគោល (Session State) ---
if 'data' not in st.session_state:
    # បញ្ចូលទិន្នន័យដែលអ្នកបានផ្តល់មក (ខេត្ត និង ក្រុង/ស្រុក)
    # ខ្ញុំបានបំពេញ "ប្រភេទ" (ក្រុង/ស្រុក) ដោយផ្អែកលើទិន្នន័យរដ្ឋបាលបច្ចុប្បន្ន
    initial_data = [
        # កំពង់ស្ពឺ
        ("កំពង់ស្ពឺ", "បរសេដ្ឋ", "ស្រុក"), ("កំពង់ស្ពឺ", "គងពិសី", "ស្រុក"), ("កំពង់ស្ពឺ", "ឱរ៉ាល់", "ស្រុក"),
        ("កំពង់ស្ពឺ", "ភ្នំស្រួច", "ស្រុក"), ("កំពង់ស្ពឺ", "សំរោងទង", "ស្រុក"), ("កំពង់ស្ពឺ", "ថ្ពង", "ស្រុក"),
        ("កំពង់ស្ពឺ", "ច្បារមន", "ក្រុង"), ("កំពង់ស្ពឺ", "ឧដុង្គម៉ែជ័យ", "ក្រុង"), ("កំពង់ស្ពឺ", "សាមគ្គីមុនីជ័យ", "ស្រុក"),
        
        # កំពត
        ("កំពត", "អង្គរជ័យ", "ស្រុក"), ("កំពត", "បន្ទាយមាស", "ស្រុក"), ("កំពត", "ឈូក", "ស្រុក"),
        ("កំពត", "ជុំគិរី", "ស្រុក"), ("កំពត", "ដងទង់", "ស្រុក"), ("កំពត", "កំពង់ត្រាច", "ស្រុក"),
        ("កំពត", "ទឹកឈូ", "ស្រុក"), ("កំពត", "កំពត", "ក្រុង"), ("កំពត", "បូកគោ", "ក្រុង"),

        # កណ្ដាល
        ("កណ្ដាល", "តាខ្មៅ", "ក្រុង"), ("កណ្ដាល", "កណ្ដាលស្ទឹង", "ស្រុក"), ("កណ្ដាល", "កៀនស្វាយ", "ស្រុក"),
        ("កណ្ដាល", "ខ្សាច់កណ្ដាល", "ស្រុក"), ("កណ្ដាល", "កោះធំ", "ស្រុក"), ("កណ្ដាល", "លើកដែក", "ស្រុក"),
        ("កណ្ដាល", "ល្វាឯម", "ស្រុក"), ("កណ្ដាល", "មុខកំពូល", "ស្រុក"), ("កណ្ដាល", "អង្គស្នួល", "ស្រុក"),
        ("កណ្ដាល", "ពញាឮ", "ស្រុក"), ("កណ្ដាល", "ស្អាង", "ស្រុក"), ("កណ្ដាល", "សំពៅពូន", "ក្រុង"), ("កណ្ដាល", "អរិយក្សត្រ", "ក្រុង"),

        # កោះកុង
        ("កោះកុង", "មណ្ឌលសីមា", "ស្រុក"), ("កោះកុង", "ស្រែ អំបិល", "ស្រុក"), ("កោះកុង", "ថ្មបាំង", "ស្រុក"),
        ("កោះកុង", "ខេមរភូមិន្ទ", "ក្រុង"), ("កោះកុង", "បុទុមសាគរ", "ស្រុក"), ("កោះកុង", "គិរីសាគរ", "ស្រុក"), ("កោះកុង", "កោះកុង", "ស្រុក"),

        # ព្រះសីហនុ
        ("ព្រះសីហនុ", "ព្រះសីហនុ", "ក្រុង"), ("ព្រះសីហនុ", "កោះរ៉ុង", "ក្រុង"), ("ព្រះសីហនុ", "ព្រៃនប់", "ស្រុក"),
        ("ព្រះសីហនុ", "ស្ទឹងហាវ", "ស្រុក"), ("ព្រះសីហនុ", "កំពង់សីលា", "ស្រុក"),

        # តាកែវ
        ("តាកែវ", "ដូនកែវ", "ក្រុង"), ("តាកែវ", "ត្រាំកក់", "ស្រុក"), ("តាកែវ", "ទ្រាំង", "ស្រុក"),
        ("តាកែវ", "អង្គរបូរី", "ស្រុក"), ("តាកែវ", "បាទី", "ស្រុក"), ("តាកែវ", "បូរីជលសារ", "ស្រុក"),
        ("តាកែវ", "គីរីវង់", "ស្រុក"), ("តាកែវ", "កោះអណ្ដែត", "ស្រុក"), ("តាកែវ", "ព្រៃកប្បាស", "ស្រុក"), ("តាកែវ", "សំរោង", "ស្រុក"),

        # កែប
        ("កែប", "ដំណាក់ចង្អើរ", "ស្រុក"), ("កែប", "កែប", "ក្រុង")
    ]

    # បង្កើត DataFrame ពីទិន្នន័យខាងលើ
    df_initial = pd.DataFrame(initial_data, columns=['ខេត្ត', 'ឈ្មោះអង្គភាព', 'ប្រភេទ'])
    df_initial['ស្ថានភាព'] = 'មិនទាន់ផ្ញើ'
    df_initial['កាលបរិច្ឆេទ'] = None
    df_initial['ផ្សេងៗ'] = '-'

    st.session_state.data = df_initial

# --- 3. មុខងារជំនួយ (Helper Functions) ---
def convert_df_to_csv(df):
    return df.to_csv(index=False).encode('utf-8')

# --- 4. ផ្នែកខាងឆ្វេង (Sidebar Filters) ---
st.sidebar.header("🔍 ស្វែងរក & ត្រងទិន្នន័យ")

# ១. ត្រងតាមខេត្ត (សំខាន់ព្រោះទិន្នន័យច្រើន)
all_provinces = st.session_state.data['ខេត្ត'].unique()
selected_province = st.sidebar.selectbox("ជ្រើសរើសខេត្ត:", ["ទាំងអស់"] + list(all_provinces))

# ២. ត្រងតាមស្ថានភាព
filter_status = st.sidebar.multiselect(
    "ត្រងតាមស្ថានភាព:",
    options=st.session_state.data['ស្ថានភាព'].unique(),
    default=st.session_state.data['ស្ថានភាព'].unique()
)

# អនុវត្តការត្រង (Apply Filters)
if selected_province == "ទាំងអស់":
    df_display = st.session_state.data[st.session_state.data['ស្ថានភាព'].isin(filter_status)]
else:
    df_display = st.session_state.data[
        (st.session_state.data['ខេត្ត'] == selected_province) & 
        (st.session_state.data['ស្ថានភាព'].isin(filter_status))
    ]

# --- 5. ផ្នែកកណ្តាល (Main Dashboard) ---
st.title("📊 ប្រព័ន្ធតាមដានរបាយការណ៍ តាមបណ្តាខេត្ត")

# ស្ថិតិសង្ខេប (Metrics)
# គណនាស្ថិតិផ្អែកលើទិន្នន័យដែលបានត្រង (ឬទិន្នន័យសរុប បើចង់បាន)
total = len(df_display)
submitted = len(df_display[df_display['ស្ថានភាព'] == 'បានផ្ញើ'])
pending = total - submitted
progress = (submitted / total) if total > 0 else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("ចំនួនអង្គភាព (បង្ហាញ)", f"{total}", "អង្គភាព")
col2.metric("បានផ្ញើរួច", f"{submitted}", delta=f"{submitted} នាក់")
col3.metric("មិនទាន់ផ្ញើ", f"{pending}", delta=f"-{pending} នាក់", delta_color="inverse")
col4.progress(progress, text=f"សម្រេចបាន {int(progress*100)}%")

st.markdown("---")

# --- 6. តារាងបញ្ចូលទិន្នន័យ (Data Editor) ---
st.subheader(f"📝 តារាងគ្រប់គ្រង - {selected_province}")

# បង្ហាញ Data Editor
edited_df = st.data_editor(
    df_display,
    column_config={
        "ស្ថានភាព": st.column_config.SelectboxColumn(
            "ស្ថានភាព",
            width="medium",
            options=["មិនទាន់ផ្ញើ", "បានផ្ញើ", "ផ្ញើយឺត"],
            required=True,
        ),
        "កាលបរិច្ឆេទ": st.column_config.DatetimeColumn(
            "កាលបរិច្ឆេទទទួល",
            format="D MMM YYYY, h:mm a",
            step=60,
        ),
        "ខេត្ត": st.column_config.TextColumn("ខេត្ត", disabled=True),
        "ឈ្មោះអង្គភាព": st.column_config.TextColumn("ឈ្មោះអង្គភាព", disabled=True),
        "ប្រភេទ": st.column_config.TextColumn("ប្រភេទ", disabled=True)
    },
    hide_index=True,
    use_container_width=True,
    num_rows="dynamic",
    key="editor" 
)

# សមកាលកម្មទិន្នន័យ (Sync Data) - សំខាន់ណាស់នៅពេលមាន Filter
# យើងត្រូវអាប់ដេតទិន្នន័យដើម (st.session_state.data) ដោយផ្អែកលើទិន្នន័យដែលបានកែ (edited_df)
# ដោយប្រើ Index ដើម្បីផ្គូផ្គង
if st.session_state.get('editor'): # ពិនិត្យមើលថាតើមានការកែប្រែទេ
    for index, row in edited_df.iterrows():
        st.session_state.data.loc[index] = row


# --- 7. មុខងារបន្ថែម (Action Buttons) ---
c1, c2, c3 = st.columns([1, 1, 2])

with c1:
    if st.button("🕒 អាប់ដេតកាលបរិច្ឆេទ (Auto Date)"):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
        # អាប់ដេតតែជួរណាដែល 'បានផ្ញើ' ហើយមិនទាន់មានកាលបរិច្ឆេទ
        mask = (st.session_state.data['ស្ថានភាព'] == 'បានផ្ញើ') & (st.session_state.data['កាលបរិច្ឆេទ'].isnull())
        st.session_state.data.loc[mask, 'កាលបរិច្ឆេទ'] = current_time
        st.success("បានអាប់ដេតកាលបរិច្ឆេទជោគជ័យ!")
        st.rerun()

with c2:
    csv = convert_df_to_csv(st.session_state.data)
    st.download_button(
        label="📥 ទាញយករបាយការណ៍ (CSV)",
        data=csv,
        file_name='provincial_report_status.csv',
        mime='text/csv',
    )

with c3:
    with st.expander("⚙️ បន្ថែមលក្ខខ័ណ្ឌថ្មី"):
        new_col = st.text_input("ឈ្មោះលក្ខខ័ណ្ឌថ្មី")
        if st.button("បន្ថែម"):
            if new_col and new_col not in st.session_state.data.columns:
                st.session_state.data[new_col] = "-"
                st.success(f"បានបន្ថែម {new_col}")
                st.rerun()