function [detections,centers,radii] = circleCalculation(dir,type,rep,sensitivity)
% Given the folder path with the images to analyze, this function processes
% whale calls. The analysis is done by applying an erosion with circular
% shape and detecting the darkest resulting circles.

% Set default type of audio
if ~exist('type','var')
    % If the parameter is not provided, set it to OR.
    type = "OR";
end
% Set representation flag
if ~exist('rep','var')
    % If the parameter is not provided, set it to zero.
    rep = 0;
end
% Set sensitivity
if ~exist('sensitivity','var')
    % If the parameter is not provided, set it to 0.9.
    sensitivity = 0.9;
end

% Configure variables depending on recording groups
if (type == "OR") % Oceanographic recordings
    lowerControl = 13;
    upperControl = 36;
elseif (type == "AADC") % AADC recordings
    lowerControl = 200;
    upperControl = 210;
end

% Load the image dataset
audioImages = imageDatastore(dir);
% Generate the mask to apply
se = strel('disk',4);

detections = zeros(1,length(audioImages.Files));
cont = 1;
for i = 1:length(audioImages.Files)
    % Load the image
    currentFile = audioImages.Files{i};
    % Apply filter to correct colors
    img = filterImage(imread(currentFile));
    [~,m] = size(img);
    % Crop the lower fraction to remove possible errors
    if (type == "OR")
        croppedImg = img(400:end,:);
    elseif (type == "AADC")
        croppedImg = img(1800:end,:);
    end
    % Apply erosion with the generated mask
    a = imerode(croppedImg,se);
    % Analysis: find dark circles
    % Returns the centers of those circles and their radii
    [centers,radii] = imfindcircles(a,[6 12],'ObjectPolarity','dark', ...
    'Sensitivity', sensitivity);
    % Representation
    if (rep == 1)
        close all
        imshow(croppedImg)
        hold on
        viscircles(centers, radii,'EdgeColor','g');
        line([0 m],[upperControl upperControl],"LineWidth",2)
        line([0 m],[lowerControl lowerControl],"LineWidth",2)
        hold off
        fprintf('Unfiltered result: %d\n',length(radii))
    end
    % Filter detections by position
    for j = 1:length(radii)
        if (centers(j,2) < lowerControl ...
                || centers(j,2) > upperControl || radii(j) < 7)
            radii(j,:) = 0;
            centers(j,:) = [0 0];
        end
    end
    radii = radii(~all(radii == 0, 2),:);
    centers = centers(~all(centers == 0, 2),:);
    % Representation
    if (rep == 1)
        close all
        imshow(croppedImg)
        hold on
        viscircles(centers, radii,'EdgeColor','g');
        line([0 m],[upperControl upperControl],"LineWidth",2)
        line([0 m],[lowerControl lowerControl],"LineWidth",2)
        hold off
        fprintf('Filtered result: %d\n',length(radii))
    end
    % Save results: number of radii = number of detections
    detections(i) = length(radii);
    centersOut(cont:cont+size(centers,1)-1,:) = centers;
    radiiOut(cont:cont+size(centers,1)-1) = radii;

    % Display progress
    if (rep == 0)
        fprintf('Iteration number: %d\n',i)
        fprintf('Analyzed audio: %d\n',i-1)
        fprintf('Result: %d\n',detections(i))
    end

    cont = cont + size(centers,1);
end
radiiOut = radiiOut';
centers = centersOut;
radii = radiiOut;
end