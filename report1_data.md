# Report 1: Data & Design
We built a synthetic dataset for Swiggy Care Copilot. It contains 600-900 row with 8  columns -order _id,user_id,issue,delivery_delay,order,past_complaints,text andintent. 
we used 4intentlabels-late delivery ,wrong item and cold food.
To generate the data , we used 5-10 templates such as "MY order is late " and "wrong item delivery".
To make it look like real data, we add 10-20% noise such as spelling mistakes, hindi-English mix and empty messages.
this help to user the model understand how real users talk.
we checked 3 metrics -class balance ,noise percentage and template coverage. Each intent is 20-30% of the data , so no single itnet dominates. Noise is 15% which is realistic.
template coverage is 100%
we chose this design because real swiggy data is hard to get and has privacy issues. With sysnthetic data,
we can train the model without using anyone's personal information.
In future , we would like to test it on real anonymised data as well.

