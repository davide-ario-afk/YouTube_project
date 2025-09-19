from src.RedditScraper import RedditScraper
from src.SubtitlesWriter import SubtitlesWriter
from src.Decider import Decider
from src.Editor import Editor
from src.Narrator import Narrator
from src.Blogger import Blogger
from src.Post import Post
from src.constants import CHANNELS_INFO


rs=RedditScraper(wait=100)
sw=SubtitlesWriter()
e=Editor()
d=Decider(reddit_scraper=rs)
n=Narrator()
b=Blogger()


#CHANNEL='Drama Diaries'
CHANNEL='Point of Dispute'
#CHANNEL='Midnight Murmurs'


posts=rs.scrape_for_channel(channel=CHANNEL)

d.upload_channel_records(channel=CHANNEL)

chosen_posts=d.choose_reddit_posts(posts=posts)

chosen_posts[0].short_flag=True                  ########################

chosen_posts=d.choose_gameplay(posts=chosen_posts)

chosen_posts=d.choose_thumbnail(posts=chosen_posts)

chosen_posts= d.choose_short_gameplay(posts=chosen_posts)

chosen_posts[0]=d.create_description(chosen_posts[0])

chosen_posts= d.format_titles(posts=chosen_posts)

chosen_posts=n.narrate(posts=chosen_posts, path="tmp_audio")

chosen_posts=sw.chain(chosen_posts, 40, "tmp_subtitles")


chosen_posts=e.chain(output_path="tmp_video", posts=chosen_posts)

print(chosen_posts[0].content_video, chosen_posts[0].title_video)

e.compose_video(conc_file="concat_video.txt",posts=chosen_posts, output_path="tmp_video/completed_video.mp4")
e.compose_short(conc_file="concat_short.txt",posts=chosen_posts, output_path="tmp_video/completed_short.mp4", final_video="tmp_video/final_video.mp4")


b.upload_video(channel_name=chosen_posts[0].channel,
               thumbnail_path=chosen_posts[0].chosen_thumbnail,
               video_path="tmp_video/completed_video.mp4",
               video_description=chosen_posts[0].description,
               video_title=chosen_posts[0].title )

b.update_channel_records(chosen_posts)


for post in chosen_posts:
    if post.short_flag:
        b.upload_video(channel_name=post.channel,
                    video_path="tmp_video/completed_short.mp4",
                    video_description="whatch the full story in my latest video! 😱😱",
                    thumbnail_path="",
                    video_title=post.title,
                    short_flag=True)


