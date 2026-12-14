"""
Written by Chenfei Tang, Aug 15, 2026
This script is used to convert .ecsv file to .csv file.
If you find any bug or have any suggestion, please contact me at ctang27@u.rochester.edu
"""

def Convert_ecsv_To_csv(PathToinput_file,output_dir):
    comments=[]
    fileToWrite = []
    with open(PathToinput_file,'r') as input_file:
        for line in input_file:
            if line.startswith("#"):
                comments.append(line)
                continue
            
            split_line = line.split()
            timestamp = split_line[0]
            ChannelRecord = [int(x) for x in split_line[1][1:-1].split(",")]
            DataLength = len([int(x) for x in split_line[2][1:-1].split(",")])


            if len(ChannelRecord) == 0:
                raise Exception("Wrong File! No Channel is recorded!")
            elif len(ChannelRecord) == 1:
                ChannelData1 = split_line[2][1:-1]
                lineToWrite = ",".join([timestamp, str(ChannelRecord[0]), ChannelData1])
                fileToWrite.append(lineToWrite)
            else:
                ChannelData1 = split_line[2][1:-1]
                ChannelData2 = split_line[3][1:-1]
                lineToWrite1 = ",".join([timestamp, str(ChannelRecord[0]), ChannelData1])
                lineToWrite2 = ",".join([timestamp, str(ChannelRecord[1]), ChannelData2])
                fileToWrite.append(lineToWrite1)
                fileToWrite.append(lineToWrite2)
                
    #Start to write output file
    #Define output file name
    output_file_name = PathToinput_file.split("/")[-1]
    output_file_name = ".".join(output_file_name.split(".")[:-1])+".csv"
    with open(output_dir + output_file_name, "w") as output_file:
        # Write the comments
        # No Official Space for Comments in .csv file
        # Leave it here for future usage if needed
        # output_file.writelines(comment + "\n" for comment in comments)
        # Write the columns
        SampleCols = ",".join(f"Sample{i}" for i in range(DataLength))
        ColHead = "Timestamp,Channel Number,"+SampleCols
        output_file.write(ColHead+"\n")
        output_file.writelines(lineToWrite + "\n" for lineToWrite in fileToWrite)

    return f"Successfully convert {input_file} to {output_dir+output_file_name}"


if __name__ == "__main__":
    import os
    # YOU MAY WANT TO CHANGE THE PATHS BELOW TO YOUR OWN PATHS
    output_file_path = "/Users/chenfei/CosmicWatch-MuonDecay/ProcessedData/"
    input_file_path="/Users/chenfei/CosmicWatch-MuonDecay/inputData/"
    target_dir = input_file_path
    start_str = "Muon"
    file_type = ".ecsv"
    
    filtered_paths = [
        os.path.join(target_dir, file)
        for file in os.listdir(target_dir)
        if file.startswith(start_str) and file.endswith(file_type)
    ]
    
    for file in filtered_paths:
            Convert_ecsv_To_csv(file,output_file_path)
