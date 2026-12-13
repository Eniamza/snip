#To-Do
#Extract the average completion time (mean) of android and iOS users.
android_time = data.loc[data['Device_Type'] == 'Android', 'Completion_Time_s']
ios_time = data.loc[data['Device_Type'] == 'iOS', 'Completion_Time_s']

#now do it yourself
android_mean = android_time.mean()
ios_mean = ios_time.mean()

print("Mean completion time for Android users in seconds:", android_mean)
print("Mean completion time for iOS users in seconds:", ios_mean)
