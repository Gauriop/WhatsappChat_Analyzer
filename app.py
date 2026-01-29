import streamlit as st
import preprocess, helper
import matplotlib.pyplot as plt
import seaborn as sns

st.sidebar.title('whatsapp chat analyzer')
uploaded_file = st.sidebar.file_uploader("Choose a file")

if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocess.preprocess(data)

    user_list = df['user'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0, "overall")

    selected_user = st.sidebar.selectbox("show analysis wrt", user_list)

    if st.sidebar.button("show Analysis"):
        # stats Area

        num_messages,words,num_media_messages,links = helper.fetch_stats(selected_user, df)
        st.title("TOP STATISTICS")
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Messages", num_messages)

        with col2:
            st.metric("Total Words", words)

        with col3:
            st.metric("Total Media Messages", num_media_messages)
        with col4:
            st.metric("Total Links", links)

#show the timeline analysis
    # 1. monthly timeline
    timeline=helper.monthly_timeline(selected_user, df)
    st.title("Monthly Timeline Analysis")
    fig,ax = plt.subplots()
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.plot(timeline['time'], timeline['message'],color='green')
    plt.xticks(rotation='vertical')
    st.pyplot(fig)

    #2.daily timeline
    daily_timeline = helper.daily_timeline(selected_user, df)
    st.title("Daily Timeline Analysis")
    fig, ax = plt.subplots()
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.plot(daily_timeline['only_date'], daily_timeline['message'])
    plt.xticks(rotation='vertical')
    st.pyplot(fig)

    #3. activity map

    st.title("Activity Map")
    col1,col2=st.columns(2)
    with col1:
        st.header("Most Busy day")
        busy_day=helper.activity_map(selected_user, df)
        fig, ax = plt.subplots()
        fig.patch.set_alpha(0)
        ax.set_facecolor('none')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        plt.xticks(rotation='vertical')
        ax.bar(busy_day.index, busy_day.values, color='green')
        st.pyplot(fig)

    with col2:
        st.header("Most busy month")
        busy_month = helper.month_activity_map(selected_user, df)
        fig, ax = plt.subplots()
        fig.patch.set_alpha(0)
        ax.set_facecolor('none')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        plt.xticks(rotation='vertical')
        ax.bar(busy_month.index, busy_month.values)
        st.pyplot(fig)

    user_heatmap=helper.activity_heatmap(selected_user, df)
    st.title("Weekly Activity Map")
    fig,ax=plt.subplots()
    fig.patch.set_alpha(0)
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.set_xlabel("period", color='white')
    ax.set_ylabel("Count", color='white')
    ax=sns.heatmap(user_heatmap)
    st.pyplot(fig)



#finding the busiest user in the group(group level)
    if selected_user == 'overall':
        st.title("Most Busiest Users")
        x,new_df=helper.fetch_most_busy_users(df)
        fig, ax = plt.subplots()
        col1,col2=st.columns(2)

        with col1:

#fig.patch.set_alpha(0) → removes white box
#ax.set_facecolor('none') → removes plot-area white
# alpha=0.6 → bars stay semi-transparent

            fig,ax = plt.subplots()

            fig.patch.set_alpha(0)
            ax.set_facecolor('none')

            ax.bar(x.index, x.values, alpha=0.6)
            ax.tick_params(axis='x', colors='white')
            ax.tick_params(axis='y', colors='white')


                #ax.set_xlabel("Users",color='white')
                #ax.set_ylabel("Messages",color='white')


            st.pyplot(fig)

            with col2:
                st.dataframe(new_df)

#wordcloud

    st.title("WordCloud")
    df_wc=helper.creat_wordcloud(selected_user, df)
    fig,ax = plt.subplots()
    ax.set_facecolor('none')
    ax.imshow(df_wc)
    ax.axis()
    for spine in ax.spines.values():
        spine.set_color("white")
        ax.tick_params(colors='white')
        fig.patch.set_alpha(0)
    st.pyplot(fig)

# most common words

    most_common_df = helper.most_common_words(selected_user, df)

    st.title("Most Common Words")

    fig, ax = plt.subplots()
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')

    ax.bar(most_common_df[0], most_common_df[1],color='green')
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    plt.xticks(rotation='vertical')

    st.pyplot(fig)

#Emoji analysis

    emoji_df=helper.emojis_helper(selected_user, df)
    st.title("Emojis Analysis")

    col1,col2=st.columns(2)

    with col1:
        st.dataframe(emoji_df)

    with col2:
        fig, ax = plt.subplots(figsize=(6, 4))

        # transparent background
        fig.patch.set_alpha(0)
        ax.set_facecolor('none')

        ax.barh(range(len(emoji_df.head())), emoji_df[1].head())

        ax.set_yticks(range(len(emoji_df.head())))
        ax.set_yticklabels([f"Emoji {i + 1}" for i in range(len(emoji_df.head()))])
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')

        ax.set_xlabel("Count",color='white')
        ax.set_title("Top Emojis Used",color='white')

        st.pyplot(fig)

        st.write("### Emoji Legend")
        for i, emo in enumerate(emoji_df[0].head()):
            st.write(f"Emoji {i + 1}: {emo}")










